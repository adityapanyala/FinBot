"""
Chat Service
Handles chat functionality with RAG integration
"""

import logging
from datetime import datetime
from typing import Optional, List, Dict, Any
from bson import ObjectId

from app.models.user import User
from app.models.chat import ChatSession, ChatMessage, MessageType
from app.models.financial_profile import FinancialProfile
from app.schemas.chat import ChatMessageCreate, ChatResponse, ChatMessageResponse, ChatSessionResponse
from app.core.rag_system import rag_system
from app.core.user_personalization import personalization_engine

logger = logging.getLogger(__name__)


class ChatService:
    """Service for handling chat operations"""
    
    @staticmethod
    async def send_message(
        user: User, 
        message_data: ChatMessageCreate
    ) -> ChatResponse:
        """Process user message and generate AI response"""
        
        try:
            # Get or create chat session
            if message_data.session_id:
                session = await ChatSession.get(message_data.session_id)
                if not session or session.user_id != str(user.id):
                    raise ValueError("Invalid session ID")
            else:
                # Create new session
                session = ChatSession(
                    user_id=str(user.id),
                    title=f"Chat {datetime.utcnow().strftime('%Y-%m-%d %H:%M')}"
                )
                await session.insert()
            
            # Save user message
            user_message = ChatMessage(
                session_id=str(session.id),
                user_id=str(user.id),
                message_type=MessageType.USER,
                content=message_data.content
            )
            await user_message.insert()
            
            # Get user context for personalized response
            user_context = await ChatService._get_user_context(user)
            
            # Build comprehensive user persona for personalization
            user_persona = await personalization_engine.build_user_financial_persona(user)
            
            # Get conversation history
            conversation_history = await ChatService._get_conversation_history(str(session.id))
            
            # Generate AI response using RAG with personalization
            start_time = datetime.utcnow()
            rag_response = await rag_system.generate_response(
                user_query=message_data.content,
                user_context=user_context,
                conversation_history=conversation_history,
                user_persona=user_persona
            )
            response_time = (datetime.utcnow() - start_time).total_seconds()
            
            # Save AI response
            ai_message = ChatMessage(
                session_id=str(session.id),
                user_id=str(user.id),
                message_type=MessageType.ASSISTANT,
                content=rag_response['response'],
                model_used=rag_response['model_used'],
                response_time=response_time,
                rag_context=rag_response['relevant_documents'],
                confidence_score=ChatService._calculate_confidence(rag_response)
            )
            await ai_message.insert()
            
            # Update session stats
            session.total_messages += 2
            session.last_message_at = datetime.utcnow()
            session.updated_at = datetime.utcnow()
            await session.save()
            
            # Return response with proper ID conversion
            user_msg_dict = user_message.model_dump()
            user_msg_dict["id"] = str(user_message.id)
            
            ai_msg_dict = ai_message.model_dump()
            ai_msg_dict["id"] = str(ai_message.id)
            
            session_dict = session.model_dump()
            session_dict["id"] = str(session.id)
            
            return ChatResponse(
                user_message=ChatMessageResponse(**user_msg_dict),
                assistant_message=ChatMessageResponse(**ai_msg_dict),
                session=ChatSessionResponse(**session_dict)
            )
            
        except Exception as e:
            logger.error(f"Error in chat service: {e}")
            
            # Create error response
            error_message = ChatMessage(
                session_id=str(session.id) if 'session' in locals() else "unknown",
                user_id=str(user.id),
                message_type=MessageType.ASSISTANT,
                content="I apologize, but I'm experiencing technical difficulties. Please try again later.",
                model_used="error"
            )
            
            if 'session' in locals():
                await error_message.insert()
                return ChatResponse(
                    user_message=ChatMessageResponse(**user_message.model_dump()) if 'user_message' in locals() else None,
                    assistant_message=ChatMessageResponse(**error_message.model_dump()),
                    session=ChatSessionResponse(**session.model_dump())
                )
            else:
                raise
    
    @staticmethod
    async def _get_user_context(user: User) -> Dict[str, Any]:
        """Get user context for personalized responses"""
        context = {
            'age': user.age,
            'risk_tolerance': user.risk_tolerance,
            'investment_experience': user.investment_experience,
            'financial_goals': user.financial_goals or []
        }
        
        # Get financial profile if available
        try:
            financial_profile = await FinancialProfile.find_one({"user_id": str(user.id)})
            if financial_profile:
                context.update({
                    'monthly_income': financial_profile.monthly_income,
                    'savings_rate': financial_profile.savings_rate,
                    'debt_to_income_ratio': financial_profile.debt_to_income_ratio,
                    'net_worth': financial_profile.net_worth
                })
        except Exception as e:
            logger.warning(f"Could not fetch financial profile: {e}")
        
        return context
    
    @staticmethod
    async def _get_conversation_history(session_id: str, limit: int = 6) -> List[Dict[str, str]]:
        """Get recent conversation history"""
        try:
            messages = await ChatMessage.find(
                {"session_id": session_id}
            ).sort("-created_at").limit(limit).to_list()
            
            # Reverse to get chronological order
            messages.reverse()
            
            history = []
            for msg in messages:
                history.append({
                    'role': 'user' if msg.message_type == MessageType.USER else 'assistant',
                    'content': msg.content
                })
            
            return history
            
        except Exception as e:
            logger.warning(f"Could not fetch conversation history: {e}")
            return []
    
    @staticmethod
    def _calculate_confidence(rag_response: Dict[str, Any]) -> float:
        """Calculate confidence score based on RAG response quality"""
        try:
            relevant_docs = rag_response.get('relevant_documents', [])
            if not relevant_docs:
                return 0.5  # Low confidence without relevant docs
            
            # Average relevance score of top documents
            avg_relevance = sum(doc.get('relevance_score', 0) for doc in relevant_docs[:3]) / min(3, len(relevant_docs))
            
            # Boost confidence if we have good relevant documents
            confidence = min(0.9, max(0.1, avg_relevance))
            
            return round(confidence, 2)
            
        except Exception:
            return 0.5
    
    @staticmethod
    async def get_chat_sessions(user: User) -> List[ChatSessionResponse]:
        """Get all chat sessions for a user"""
        try:
            sessions = await ChatSession.find(
                {"user_id": str(user.id)}
            ).sort("-updated_at").to_list()
            
            return [ChatSessionResponse(**session.model_dump()) for session in sessions]
            
        except Exception as e:
            logger.error(f"Error fetching chat sessions: {e}")
            return []
    
    @staticmethod
    async def get_conversation(user: User, session_id: str) -> Optional[Dict[str, Any]]:
        """Get full conversation for a session"""
        try:
            # Verify session ownership
            session = await ChatSession.get(session_id)
            if not session or session.user_id != str(user.id):
                return None
            
            # Get messages
            messages = await ChatMessage.find(
                {"session_id": session_id}
            ).sort("created_at").to_list()
            
            return {
                'session': ChatSessionResponse(**session.model_dump()),
                'messages': [ChatMessageResponse(**msg.model_dump()) for msg in messages]
            }
            
        except Exception as e:
            logger.error(f"Error fetching conversation: {e}")
            return None
