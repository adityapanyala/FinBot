"""
User Schemas
"""

from pydantic import BaseModel, EmailStr, Field, validator
from typing import Optional, List
from datetime import datetime

from app.models.user import UserRole


class UserBase(BaseModel):
    """Base user schema"""
    email: EmailStr
    username: str = Field(..., min_length=3, max_length=50)
    full_name: str = Field(..., min_length=1, max_length=100)


class UserCreate(UserBase):
    """Schema for creating a user"""
    password: str = Field(..., min_length=8, max_length=100)
    age: Optional[int] = Field(default=None, ge=18, le=100)
    phone: Optional[str] = None
    location: Optional[str] = None
    
    @validator('password')
    def validate_password(cls, v):
        """Validate password strength"""
        if len(v) < 8:
            raise ValueError('Password must be at least 8 characters long')
        if not any(c.isupper() for c in v):
            raise ValueError('Password must contain at least one uppercase letter')
        if not any(c.islower() for c in v):
            raise ValueError('Password must contain at least one lowercase letter')
        if not any(c.isdigit() for c in v):
            raise ValueError('Password must contain at least one digit')
        return v


class UserUpdate(BaseModel):
    """Schema for updating user information"""
    full_name: Optional[str] = Field(None, min_length=1, max_length=100)
    age: Optional[int] = Field(None, ge=18, le=100)
    phone: Optional[str] = None
    location: Optional[str] = None
    risk_tolerance: Optional[str] = None
    investment_experience: Optional[str] = None
    financial_goals: Optional[List[str]] = None


class UserResponse(UserBase):
    """Schema for user response"""
    id: str = Field(..., alias="_id")
    role: UserRole
    is_active: bool
    is_verified: bool
    age: Optional[int] = None
    phone: Optional[str] = None
    location: Optional[str] = None
    risk_tolerance: Optional[str] = None
    investment_experience: Optional[str] = None
    financial_goals: Optional[List[str]] = None
    created_at: datetime
    last_login: Optional[datetime] = None
    
    class Config:
        from_attributes = True
        populate_by_name = True
        
    @classmethod
    def from_mongo(cls, user_data):
        """Convert MongoDB document to UserResponse"""
        if isinstance(user_data, dict):
            user_data["id"] = str(user_data.get("_id", user_data.get("id", "")))
            if "_id" in user_data:
                del user_data["_id"]
        return cls(**user_data)


class UserLogin(BaseModel):
    """Schema for user login"""
    email: EmailStr
    password: str


class Token(BaseModel):
    """Token response schema"""
    access_token: str
    token_type: str = "bearer"
    expires_in: int
    user: UserResponse


class TokenData(BaseModel):
    """Token data schema"""
    user_id: Optional[str] = None
