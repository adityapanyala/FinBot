"""
Chat API Routes
"""

from fastapi import APIRouter, Depends, HTTPException, status
from typing import List

from app.core.security import get_current_user
from app.models.user import User
from app.models.chat import ChatSession, ChatMessage
from app.schemas.chat import (
    ChatMessageCreate, ChatMessageResponse, ChatSessionCreate, 
    ChatSessionResponse, ChatConversation, ChatResponse
)

router = APIRouter()


@router.get("/sessions", response_model=List[ChatSessionResponse])
async def get_chat_sessions(current_user: User = Depends(get_current_user)):
    """Get all chat sessions for current user"""
    sessions = await ChatSession.find({"user_id": str(current_user.id)}).to_list()
    return [ChatSessionResponse(**session.model_dump()) for session in sessions]


@router.post("/sessions", response_model=ChatSessionResponse)
async def create_chat_session(
    session_data: ChatSessionCreate,
    current_user: User = Depends(get_current_user)
):
    """Create a new chat session"""
    session = ChatSession(
        user_id=str(current_user.id),
        title=session_data.title,
        financial_context=session_data.financial_context or {},
        tags=session_data.tags or []
    )
    await session.insert()
    return ChatSessionResponse(**session.model_dump())


@router.get("/sessions/{session_id}", response_model=ChatConversation)
async def get_chat_conversation(
    session_id: str,
    current_user: User = Depends(get_current_user)
):
    """Get full conversation for a session"""
    
    # Verify session belongs to user
    session = await ChatSession.get(session_id)
    if not session or session.user_id != str(current_user.id):
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Chat session not found"
        )
    
    # Get all messages for session
    messages = await ChatMessage.find({"session_id": session_id}).sort("+created_at").to_list()
    
    return ChatConversation(
        session=ChatSessionResponse(**session.model_dump()),
        messages=[ChatMessageResponse(**msg.model_dump()) for msg in messages]
    )


@router.post("/message", response_model=ChatResponse)
async def send_message(
    message_data: ChatMessageCreate,
    current_user: User = Depends(get_current_user)
):
    """Send a message and get AI response"""
    
    from app.services.chat_service import ChatService
    import logging
    
    logger = logging.getLogger(__name__)
    
    try:
        logger.info(f"💬 Received message from user {current_user.email}: {message_data.content[:50]}...")
        response = await ChatService.send_message(current_user, message_data)
        logger.info(f"✅ Response generated successfully for user {current_user.email}")
        return response
    except Exception as e:
        logger.error(f"❌ Error in send_message: {e}", exc_info=True)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Failed to process message: {str(e)}"
        )
