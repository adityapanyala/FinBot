"""
FinBot - Personalized Finance Chatbot
FastAPI Main Application
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
import uvicorn
import logging
from contextlib import asynccontextmanager

from app.core.config import settings
from app.core.database import init_database
from app.api.routes import api_router

logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Application lifespan events"""
    # Startup
    print("🚀 Starting application initialization...")
    await init_database()
    print("✅ Database initialized")
    
    # Initialize RAG system
    print("🔧 Importing RAG system...")
    try:
        from app.core.rag_system import rag_system
        print("🔧 RAG system imported successfully")
        print("🔧 Starting RAG system initialization...")
        await rag_system.initialize()
        print("✅ RAG system initialized successfully")
        logger.info("RAG system initialized successfully")
    except ImportError as e:
        print(f"❌ Failed to import RAG system: {e}")
        logger.error(f"Failed to import RAG system: {e}")
    except Exception as e:
        print(f"❌ Failed to initialize RAG system: {e}")
        logger.error(f"Failed to initialize RAG system: {e}")
        import traceback
        traceback.print_exc()
    
    yield
    # Shutdown
    pass


# Create FastAPI application
app = FastAPI(
    title="FinBot API",
    description="Personalized Finance Chatbot powered by RAG and Generative AI",
    version="1.0.0",
    lifespan=lifespan
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.ALLOWED_HOSTS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include API routes
app.include_router(api_router, prefix="/api/v1")


@app.get("/")
async def root():
    """Root endpoint"""
    return JSONResponse({
        "message": "Welcome to FinBot API",
        "version": "1.0.0",
        "status": "running"
    })


@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return JSONResponse({
        "status": "healthy",
        "service": "FinBot API"
    })

@app.get("/debug/rag")
async def debug_rag():
    """Debug RAG system status"""
    from app.core.rag_system import rag_system
    from app.core.config import settings
    import os
    
    return JSONResponse({
        "rag_initialized": rag_system.is_initialized,
        "has_gemini_model": rag_system.gemini_model is not None,
        "gemini_key_configured": bool(settings.GEMINI_API_KEY or os.getenv('GEMINI_API_KEY')),
        "gemini_key_length": len(settings.GEMINI_API_KEY) if settings.GEMINI_API_KEY else 0,
        "env_gemini_key_length": len(os.getenv('GEMINI_API_KEY', ''))
    })

@app.post("/debug/test-chat")
async def test_chat():
    """Test chat functionality directly"""
    from app.core.rag_system import rag_system
    
    try:
        response = await rag_system.generate_response(
            user_query="What is PPF?",
            user_context=None,
            conversation_history=None,
            user_persona=None
        )
        return JSONResponse({
            "success": True,
            "response": response
        })
    except Exception as e:
        return JSONResponse({
            "success": False,
            "error": str(e)
        })


if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True
    )
