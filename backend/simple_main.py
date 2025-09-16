"""
Simple FastAPI server without RAG dependencies for initial testing
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

# Create FastAPI application
app = FastAPI(
    title="FinBot API",
    description="Personalized Finance Chatbot powered by AI",
    version="1.0.0"
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
async def root():
    """Root endpoint"""
    return JSONResponse({
        "message": "Welcome to FinBot API - Indian Financial Advisor",
        "version": "1.0.0",
        "status": "running",
        "features": [
            "Indian Tax Planning (Section 80C, 80D)",
            "Investment Advice (PPF, ELSS, Mutual Funds)",
            "Personalized Recommendations",
            "Cultural Context for Indian Families"
        ]
    })

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return JSONResponse({
        "status": "healthy",
        "service": "FinBot API",
        "message": "Ready to provide Indian financial advice! 🇮🇳"
    })

@app.get("/api/v1/test")
async def test_endpoint():
    """Test endpoint for frontend connectivity"""
    return JSONResponse({
        "message": "Backend connection successful!",
        "timestamp": "2024-01-01T00:00:00Z",
        "indian_features": {
            "tax_planning": "Section 80C, 80D optimization",
            "investments": "PPF, ELSS, SIP planning",
            "insurance": "Health, Term Life coverage",
            "banking": "UPI, Digital payments"
        }
    })

@app.post("/api/v1/auth/register")
async def register(request: dict):
    """Mock registration endpoint"""
    return JSONResponse({
        "message": "User registered successfully!",
        "user": {
            "id": "mock-user-123",
            "email": request.get("email", "user@example.com"),
            "created_at": "2024-01-01T00:00:00Z"
        },
        "token": "mock-jwt-token-12345"
    })

@app.post("/api/v1/auth/login")
async def login(request: dict):
    """Mock login endpoint"""
    return JSONResponse({
        "message": "Login successful!",
        "user": {
            "id": "mock-user-123",
            "email": request.get("email", "user@example.com")
        },
        "token": "mock-jwt-token-12345"
    })

@app.get("/api/v1/users/me")
async def get_current_user():
    """Mock current user endpoint"""
    return JSONResponse({
        "id": "mock-user-123",
        "email": "user@example.com",
        "created_at": "2024-01-01T00:00:00Z",
        "financial_profile": {
            "risk_tolerance": "moderate",
            "investment_goals": ["retirement", "tax_saving"],
            "is_indian_user": True
        }
    })

@app.post("/api/v1/chat/message")
async def send_message(request: dict):
    """Mock chat endpoint with Indian financial advice"""
    user_message = request.get("content", "")
    
    # Simple mock responses for Indian financial queries
    if any(keyword in user_message.lower() for keyword in ["ppf", "provident fund"]):
        mock_response = "PPF (Public Provident Fund) is an excellent tax-saving investment option in India. You can invest up to ₹1.5 lakh per year under Section 80C and enjoy tax-free returns after 15 years. Current interest rate is around 7.1%."
    elif any(keyword in user_message.lower() for keyword in ["elss", "tax saving"]):
        mock_response = "ELSS (Equity Linked Savings Scheme) mutual funds are great for tax saving under Section 80C. They offer potential for higher returns than traditional tax-saving options with just 3 years lock-in period."
    elif any(keyword in user_message.lower() for keyword in ["sip", "systematic"]):
        mock_response = "SIP (Systematic Investment Plan) is perfect for disciplined investing. Start with ₹1000/month in diversified equity funds. Given your Indian context, consider large-cap and mid-cap funds for balanced growth."
    else:
        mock_response = f"Thank you for your question about: '{user_message}'. As your Indian financial advisor, I recommend consulting our comprehensive guides on PPF, ELSS, and SIP investments for building wealth while saving taxes under Section 80C."
    
    return JSONResponse({
        "response": mock_response,
        "timestamp": "2024-01-01T00:00:00Z",
        "session_id": "mock-session-123"
    })

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "simple_main:app",
        host="127.0.0.1",
        port=8000,
        reload=True
    )
