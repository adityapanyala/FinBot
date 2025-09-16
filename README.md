# FinBot - Personalized Finance Chatbot

## 🎯 Project Overview

FinBot is an AI-powered personal finance assistant that leverages Retrieval-Augmented Generation (RAG) and Generative AI to provide personalized wealth management advice. Built for young professionals and students, it democratizes access to sophisticated financial guidance.

## 🚀 Features

- **Intelligent Chat Interface**: Natural language conversations about finance
- **RAG-Powered Knowledge**: Real-time retrieval of financial information
- **Personalized Recommendations**: AI-driven investment and budgeting advice
- **Secure User Profiles**: Safe storage of financial goals and preferences
- **Real-time Market Data**: Live financial market integration
- **Modern UI/UX**: Beautiful, responsive interface built with React

## 🏗️ Architecture

### Backend (FastAPI)

- RESTful API with automatic documentation
- RAG system using LangChain + ChromaDB
- OpenAI GPT-4 integration
- PostgreSQL database
- JWT authentication

### Frontend (React + TypeScript)

- Modern, responsive UI
- Real-time chat interface
- User dashboard and analytics
- Mobile-friendly design

### AI/ML Components

- **RAG System**: ChromaDB vector store with sentence-transformers
- **LLM**: OpenAI GPT-4 for conversation generation
- **Embeddings**: sentence-transformers/all-MiniLM-L6-v2
- **Financial Analysis**: Custom algorithms for portfolio optimization

## 🛠️ Technology Stack

- **Backend**: FastAPI, Python 3.11+
- **Frontend**: React 18, TypeScript, Tailwind CSS
- **Database**: PostgreSQL, ChromaDB
- **AI/ML**: OpenAI GPT-4, LangChain, sentence-transformers
- **Authentication**: JWT tokens
- **Deployment**: Docker, cloud-ready

## 📦 Installation

### Prerequisites

- Python 3.11+
- Node.js 18+
- PostgreSQL
- OpenAI API key

### Backend Setup

```bash
cd backend
pip install -r requirements.txt
python -m uvicorn main:app --reload
```

### Frontend Setup

```bash
cd frontend
npm install
npm start
```

## 🔒 Security Features

- End-to-end encryption for sensitive data
- JWT-based authentication
- CORS protection
- Input validation and sanitization
- Compliance with financial data regulations

## 🎯 SDG Alignment

This project supports UN Sustainable Development Goals:

- **SDG 8**: Decent Work and Economic Growth
- **SDG 10**: Reduced Inequalities

By providing accessible financial education and personalized advice, FinBot empowers individuals to achieve financial stability and economic empowerment.

## 📄 License

MIT License - see LICENSE file for details.
