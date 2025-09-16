# FinBot Deployment Guide

## 🚀 Complete Setup Instructions

### Prerequisites
- Python 3.11+ (tested with 3.12.7)
- Node.js 18+
- MongoDB (local or Atlas)
- Google Gemini API key

### Quick Start

#### 1. Backend Setup
```bash
# Install dependencies
cd backend
pip install -r requirements.txt

# Configure environment
cp ../.env.example .env
# Edit .env with your API keys and settings

# Start backend server
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

#### 2. Frontend Setup
```bash
# Install dependencies
cd frontend
npm install

# Start development server
npm start
```

#### 3. Populate Knowledge Base
```bash
# From project root
python scripts/populate_indian_knowledge.py
```

## 🇮🇳 Indian Context Features

### Knowledge Base Content
- **9 Indian Financial Topics**: PPF, ELSS, Section 80C, NPS, EPF, banking, insurance, real estate, tax planning
- **Cultural Context**: Joint family planning, festival expenses, monsoon considerations
- **Regulatory Framework**: RBI, SEBI, IRDAI guidelines
- **Local Terminology**: Indian financial terms and instruments

### Personalization Features
- **Life Stage Optimization**: Career-specific advice from early career to retirement
- **Risk Profile Matching**: Conservative to aggressive investment strategies
- **Behavioral Learning**: Adapts based on user interaction patterns
- **City Tier Awareness**: Different advice for metro, tier-2, and tier-3 cities

## 🔧 Configuration

### Environment Variables
```env
# Required
GEMINI_API_KEY=your_gemini_api_key
MONGODB_URI=mongodb://localhost:27017/finbot
SECRET_KEY=your_secure_secret_key

# Optional
ALPHA_VANTAGE_API_KEY=your_key_for_market_data
FRONTEND_URL=http://localhost:3000
```

### API Endpoints
- **Backend**: http://localhost:8000
- **API Docs**: http://localhost:8000/docs
- **Frontend**: http://localhost:3000

## 📱 Mobile Responsiveness

The frontend is built mobile-first with:
- **Responsive Design**: Tailwind CSS breakpoints
- **Touch Optimization**: Large tap targets for mobile users
- **Progressive Web App**: Service worker ready
- **Indian UX Patterns**: Familiar design patterns for Indian users

## 🔒 Security Features

- **JWT Authentication**: Secure token-based auth
- **Input Validation**: Pydantic schemas
- **CORS Protection**: Configured for Indian domains
- **Environment Security**: Secrets management
- **Data Encryption**: Sensitive data protection

## 🚀 Production Deployment

### Docker Deployment
```bash
# Build and run with Docker Compose
docker-compose up --build

# Or build individually
docker build -t finbot-backend ./backend
docker build -t finbot-frontend ./frontend
```

### Cloud Deployment Options

#### Option 1: Vercel + Railway
- **Frontend**: Deploy to Vercel
- **Backend**: Deploy to Railway
- **Database**: MongoDB Atlas

#### Option 2: AWS
- **Frontend**: S3 + CloudFront
- **Backend**: ECS or Lambda
- **Database**: DocumentDB or MongoDB Atlas

#### Option 3: Google Cloud
- **Frontend**: Firebase Hosting
- **Backend**: Cloud Run
- **Database**: MongoDB Atlas

### Environment-Specific Configurations

#### Development
```env
ENVIRONMENT=development
DEBUG=True
CORS_ORIGINS=["http://localhost:3000"]
```

#### Production
```env
ENVIRONMENT=production
DEBUG=False
CORS_ORIGINS=["https://yourdomain.com"]
```

## 📊 Monitoring & Analytics

### Health Checks
- **Backend**: `/health` endpoint
- **Frontend**: Service worker status
- **Database**: Connection monitoring

### Performance Optimization
- **Frontend**: Code splitting, lazy loading
- **Backend**: Async operations, connection pooling
- **Database**: Indexes on frequently queried fields

## 🔧 Troubleshooting

### Common Issues

#### Backend Won't Start
```bash
# Check Python version
python --version

# Install dependencies
pip install -r requirements.txt --force-reinstall

# Check MongoDB connection
python -c "from pymongo import MongoClient; print(MongoClient().admin.command('ping'))"
```

#### Frontend Build Errors
```bash
# Clear cache and reinstall
rm -rf node_modules package-lock.json
npm install

# Check Node version
node --version
npm --version
```

#### RAG System Issues
```bash
# Test ChromaDB
python -c "import chromadb; print('ChromaDB OK')"

# Test Gemini API
python -c "import google.generativeai as genai; print('Gemini OK')"
```

## 📈 Scaling Considerations

### Database Scaling
- **Indexing**: Create indexes for user queries
- **Sharding**: Consider sharding for large user bases
- **Caching**: Redis for session and chat caching

### API Scaling
- **Load Balancing**: Multiple backend instances
- **Rate Limiting**: Prevent API abuse
- **CDN**: Static asset delivery

### AI/ML Scaling
- **API Limits**: Monitor Gemini API usage
- **Caching**: Cache frequent responses
- **Fallbacks**: Multiple AI providers

## 🇮🇳 India-Specific Deployment

### Compliance
- **Data Localization**: Store Indian user data in India
- **RBI Guidelines**: Follow financial data regulations
- **GDPR/DPDP**: Privacy compliance

### Performance for India
- **CDN**: Use India-specific CDN endpoints
- **Server Location**: Deploy in Mumbai/Bangalore regions
- **Payment Integration**: UPI, digital wallets support

## 📞 Support

### Documentation
- **API Docs**: Available at `/docs` endpoint
- **User Guide**: Built-in help system
- **Developer Guide**: This document

### Contact
- **Technical Issues**: Check logs and error messages
- **Feature Requests**: Use GitHub issues
- **General Support**: Built-in chat system

This deployment guide ensures FinBot can be successfully deployed for Indian users with optimal performance and compliance.
