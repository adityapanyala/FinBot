"""
Application Configuration
"""

from pydantic_settings import BaseSettings
from typing import List, Optional
import os
from pathlib import Path


class Settings(BaseSettings):
    """Application settings"""
    
    # Project
    PROJECT_NAME: str = "FinBot"
    VERSION: str = "1.0.0"
    API_V1_STR: str = "/api/v1"
    
    # Environment
    ENVIRONMENT: str = "development"
    DEBUG: bool = True
    
    # Database
    MONGODB_URI: str = "mongodb://localhost:27017/finbot"
    MONGODB_DATABASE: str = "finbot"
    
    # Security
    SECRET_KEY: str = "your-secret-key-change-in-production"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    ALGORITHM: str = "HS256"
    
    # Google Gemini API
    GEMINI_API_KEY: Optional[str] = None
    
    # ChromaDB
    CHROMA_DB_PATH: str = "./data/chroma_db"
    
    # CORS
    ALLOWED_HOSTS: List[str] = ["http://localhost:3000", "http://127.0.0.1:3000"]
    FRONTEND_URL: Optional[str] = "http://localhost:3000"
    
    # Financial APIs (Optional)
    ALPHA_VANTAGE_API_KEY: Optional[str] = None
    FINANCIAL_MODELING_PREP_API_KEY: Optional[str] = None
    
    # File paths
    BASE_DIR: Path = Path(__file__).resolve().parent.parent.parent
    DATA_DIR: Path = BASE_DIR / "data"
    FINANCIAL_DOCS_DIR: Path = DATA_DIR / "financial_documents"
    
    class Config:
        case_sensitive = True
        env_file = "../.env"  # Look in parent directory (FinBot root)


# Create settings instance
settings = Settings()

# Create directories if they don't exist
settings.DATA_DIR.mkdir(exist_ok=True)
settings.FINANCIAL_DOCS_DIR.mkdir(exist_ok=True)
Path(settings.CHROMA_DB_PATH).parent.mkdir(parents=True, exist_ok=True)
