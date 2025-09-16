"""
Database Configuration and Connection
"""

from motor.motor_asyncio import AsyncIOMotorClient, AsyncIOMotorDatabase
from beanie import init_beanie
import logging

from app.core.config import settings
from app.models.user import User
from app.models.chat import ChatSession, ChatMessage
from app.models.financial_profile import FinancialProfile
from app.models.portfolio import Investment, PortfolioSummary, Goal, Transaction

logger = logging.getLogger(__name__)


class Database:
    client: AsyncIOMotorClient = None
    database: AsyncIOMotorDatabase = None


db = Database()


async def connect_to_mongo():
    """Create database connection"""
    try:
        db.client = AsyncIOMotorClient(settings.MONGODB_URI)
        db.database = db.client[settings.MONGODB_DATABASE]
        
        # Test connection
        await db.client.server_info()
        logger.info("Connected to MongoDB successfully")
        
    except Exception as e:
        logger.error(f"Failed to connect to MongoDB: {e}")
        raise


async def close_mongo_connection():
    """Close database connection"""
    if db.client:
        db.client.close()
        logger.info("Disconnected from MongoDB")


async def init_database():
    """Initialize database and document models"""
    await connect_to_mongo()
    
    # Initialize Beanie with document models
    await init_beanie(
        database=db.database,
        document_models=[
            User,
            ChatSession,
            ChatMessage,
            FinancialProfile,
            Investment,
            PortfolioSummary,
            Goal,
            Transaction
        ]
    )
    
    logger.info("Database initialized successfully")


def get_database() -> AsyncIOMotorDatabase:
    """Get database instance"""
    return db.database
