"""
User Model
"""

from beanie import Document
from pydantic import EmailStr, Field
from typing import Optional, List
from datetime import datetime
from enum import Enum


class UserRole(str, Enum):
    USER = "user"
    ADMIN = "admin"


class User(Document):
    """User document model"""
    
    email: EmailStr = Field(..., unique=True, index=True)
    username: str = Field(..., min_length=3, max_length=50, unique=True, index=True)
    full_name: str = Field(..., min_length=1, max_length=100)
    hashed_password: str
    role: UserRole = Field(default=UserRole.USER)
    is_active: bool = Field(default=True)
    is_verified: bool = Field(default=False)
    
    # Profile information
    age: Optional[int] = Field(default=None, ge=18, le=100)
    phone: Optional[str] = None
    location: Optional[str] = None
    
    # Financial preferences
    risk_tolerance: Optional[str] = Field(default="moderate")  # conservative, moderate, aggressive
    investment_experience: Optional[str] = Field(default="beginner")  # beginner, intermediate, advanced
    financial_goals: Optional[List[str]] = Field(default_factory=list)
    
    # Timestamps
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)
    last_login: Optional[datetime] = None
    
    class Settings:
        name = "users"
        indexes = [
            "email",
            "username",
            "created_at"
        ]
    
    def __str__(self):
        return f"User(email={self.email}, username={self.username})"
