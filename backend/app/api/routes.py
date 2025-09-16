"""
API Routes Configuration
"""

from fastapi import APIRouter

from app.api.auth import router as auth_router
from app.api.users import router as users_router
from app.api.chat import router as chat_router
from app.api.financial import router as financial_router
from app.api.portfolio import router as portfolio_router

# Create main API router
api_router = APIRouter()

# Include all route modules
api_router.include_router(auth_router, prefix="/auth", tags=["authentication"])
api_router.include_router(users_router, prefix="/users", tags=["users"])
api_router.include_router(chat_router, prefix="/chat", tags=["chat"])
api_router.include_router(financial_router, prefix="/financial", tags=["financial"])
api_router.include_router(portfolio_router, prefix="/portfolio", tags=["portfolio"])
