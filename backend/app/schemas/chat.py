"""
Chat Schemas
"""

from pydantic import BaseModel, Field
from typing import Optional, List, Dict, Any
from datetime import datetime

from app.models.chat import MessageType


class ChatMessageCreate(BaseModel):
    """Schema for creating a chat message"""
    content: str = Field(..., min_length=1)
    session_id: Optional[str] = None  # If None, create new session


class ChatMessageResponse(BaseModel):
    """Schema for chat message response"""
    id: str
    session_id: str
    message_type: MessageType
    content: str
    model_used: Optional[str] = None
    tokens_used: Optional[int] = None
    response_time: Optional[float] = None
    confidence_score: Optional[float] = None
    created_at: datetime
    
    class Config:
        from_attributes = True


class ChatSessionCreate(BaseModel):
    """Schema for creating a chat session"""
    title: Optional[str] = "New Chat"
    financial_context: Optional[Dict[str, Any]] = None
    tags: Optional[List[str]] = None


class ChatSessionResponse(BaseModel):
    """Schema for chat session response"""
    id: str
    user_id: str
    title: str
    total_messages: int
    total_tokens: int
    financial_context: Optional[Dict[str, Any]] = None
    tags: List[str]
    is_active: bool
    created_at: datetime
    updated_at: datetime
    last_message_at: Optional[datetime] = None
    
    class Config:
        from_attributes = True


class ChatSessionUpdate(BaseModel):
    """Schema for updating chat session"""
    title: Optional[str] = None
    financial_context: Optional[Dict[str, Any]] = None
    tags: Optional[List[str]] = None
    is_active: Optional[bool] = None


class ChatConversation(BaseModel):
    """Schema for full conversation response"""
    session: ChatSessionResponse
    messages: List[ChatMessageResponse]


class ChatResponse(BaseModel):
    """Schema for chat API response"""
    user_message: ChatMessageResponse
    assistant_message: ChatMessageResponse
    session: ChatSessionResponse
