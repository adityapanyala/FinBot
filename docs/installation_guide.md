# FinBot Installation Guide

## Prerequisites

### Required Software
- **Python 3.11+** (tested with 3.12.7)
- **Node.js 18+** and npm
- **MongoDB** (local or MongoDB Atlas)
- **Git**

### API Keys Needed
- **Google Gemini API Key** (from Google AI Studio)
- **MongoDB Connection String** (if using MongoDB Atlas)

## Installation Steps

### 1. Clone and Setup Project

```bash
git clone <your-repository-url>
cd FinBot
```

### 2. Run Setup Script

```bash
python scripts/setup.py
```

This will:
- Install Python dependencies
- Install Node.js dependencies  
- Create necessary directories
- Check environment configuration

### 3. Configure Environment

```bash
# Copy environment template
copy .env.example .env

# Edit .env file with your settings
notepad .env  # or your preferred editor
```

**Required configurations:**
```env
# Google Gemini API Key (get from https://aistudio.google.com/app/apikey)
GEMINI_API_KEY=your_gemini_api_key_here

# MongoDB (local or Atlas)
MONGODB_URI=mongodb://localhost:27017/finbot

# JWT Secret (generate a secure random string)
SECRET_KEY=your-super-secret-jwt-key-here
```

### 4. Install and Start MongoDB

#### Option A: Local MongoDB
```bash
# Download and install MongoDB Community Edition
# Start MongoDB service
mongod --dbpath ./data/mongodb
```

#### Option B: MongoDB Atlas (Cloud)
1. Create account at [MongoDB Atlas](https://www.mongodb.com/atlas)
2. Create a cluster
3. Get connection string
4. Update `MONGODB_URI` in `.env`

### 5. Start Development Servers

#### Backend (Terminal 1)
```bash
cd backend
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

#### Frontend (Terminal 2)
```bash
cd frontend
npm start
```

## Verification

### Test Backend
1. Open http://localhost:8000
2. Check http://localhost:8000/docs for API documentation
3. Test health endpoint: http://localhost:8000/health

### Test Frontend
1. Open http://localhost:3000
2. Check console for any errors

## Troubleshooting

### Common Issues

#### Python Dependencies
```bash
# If pip install fails, try:
pip install --upgrade pip
pip install -r backend/requirements.txt --force-reinstall
```

#### Node.js Dependencies
```bash
# If npm install fails, try:
cd frontend
npm cache clean --force
npm install
```

#### MongoDB Connection
```bash
# Test MongoDB connection
python -c "from pymongo import MongoClient; print('MongoDB OK' if MongoClient('mongodb://localhost:27017').admin.command('ping') else 'MongoDB Failed')"
```

#### Port Conflicts
- Backend (8000): Change port in uvicorn command
- Frontend (3000): Change port in package.json or use PORT environment variable

### Getting API Keys

#### Google Gemini API
1. Visit [Google AI Studio](https://aistudio.google.com/app/apikey)
2. Create or select project
3. Generate API key
4. Copy to `.env` file

## Project Structure

```
FinBot/
├── backend/           # FastAPI backend
│   ├── app/          # Application code
│   ├── requirements.txt
│   └── Dockerfile
├── frontend/         # React frontend
│   ├── src/         # Source code
│   ├── package.json
│   └── Dockerfile
├── data/            # Data storage
├── scripts/         # Utility scripts
└── docs/           # Documentation
```

## Development Workflow

1. **Backend changes**: Server auto-reloads with `--reload` flag
2. **Frontend changes**: React hot-reloads automatically
3. **Database changes**: Use MongoDB Compass or command line
4. **API testing**: Use FastAPI docs at `/docs` endpoint

## Production Deployment

See `docs/deployment_guide.md` for production deployment instructions.
