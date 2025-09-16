"""
Chat Models
"""

from beanie import Document, Link
from pydantic import Field
from typing import Optional, List, Dict, Any
from datetime import datetime
from enum import Enum

from app.models.user import User


class MessageType(str, Enum):
    USER = "user"
    ASSISTANT = "assistant"
    SYSTEM = "system"


class ChatMessage(Document):
    """Individual chat message"""
    
    session_id: str = Field(..., index=True)
    user_id: str = Field(..., index=True)
    
    message_type: MessageType
    content: str = Field(..., min_length=1)
    
    # AI-specific fields
    model_used: Optional[str] = None  # e.g., "gemini-pro"
    tokens_used: Optional[int] = None
    response_time: Optional[float] = None  # in seconds
    
    # RAG-specific fields
    rag_context: Optional[List[Dict[str, Any]]] = None  # Retrieved documents
    confidence_score: Optional[float] = None
    
    # Metadata
    metadata: Optional[Dict[str, Any]] = Field(default_factory=dict)
    
    # Timestamps
    created_at: datetime = Field(default_factory=datetime.utcnow)
    
    class Settings:
        name = "chat_messages"
        indexes = [
            "session_id",
            "user_id",
            "created_at",
            "message_type"
        ]


class ChatSession(Document):
    """Chat session container"""
    
    user_id: str = Field(..., index=True)
    title: str = Field(default="New Chat")
    
    # Session metadata
    total_messages: int = Field(default=0)
    total_tokens: int = Field(default=0)
    
    # Financial context for this session
    financial_context: Optional[Dict[str, Any]] = Field(default_factory=dict)
    tags: List[str] = Field(default_factory=list)  # e.g., ["investment", "budgeting"]
    
    # Session status
    is_active: bool = Field(default=True)
    
    # Timestamps
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)
    last_message_at: Optional[datetime] = None
    
    class Settings:
        name = "chat_sessions"
        indexes = [
            "user_id",
            "created_at",
            "updated_at",
            "is_active"
        ]
    
    def __str__(self):
        return f"ChatSession(id={self.id}, user_id={self.user_id}, title={self.title})"
