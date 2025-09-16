# FinBot Project Structure

```
FinBot/
├── README.md
├── docker-compose.yml
├── .env.example
├── .gitignore
│
├── backend/                    # FastAPI Backend
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py            # FastAPI application entry point
│   │   ├── config.py          # Configuration settings
│   │   ├── database.py        # Database connection and models
│   │   │
│   │   ├── models/            # SQLAlchemy models
│   │   │   ├── __init__.py
│   │   │   ├── user.py
│   │   │   ├── chat.py
│   │   │   └── financial_profile.py
│   │   │
│   │   ├── schemas/           # Pydantic schemas
│   │   │   ├── __init__.py
│   │   │   ├── user.py
│   │   │   ├── chat.py
│   │   │   └── financial.py
│   │   │
│   │   ├── api/               # API routes
│   │   │   ├── __init__.py
│   │   │   ├── auth.py
│   │   │   ├── chat.py
│   │   │   ├── users.py
│   │   │   └── financial.py
│   │   │
│   │   ├── core/              # Core functionality
│   │   │   ├── __init__.py
│   │   │   ├── security.py    # JWT and password hashing
│   │   │   ├── rag_system.py  # RAG implementation
│   │   │   ├── ai_models.py   # AI model integrations
│   │   │   └── financial_engine.py # Financial analysis logic
│   │   │
│   │   ├── services/          # Business logic
│   │   │   ├── __init__.py
│   │   │   ├── auth_service.py
│   │   │   ├── chat_service.py
│   │   │   └── financial_service.py
│   │   │
│   │   └── utils/             # Utility functions
│   │       ├── __init__.py
│   │       ├── validators.py
│   │       └── helpers.py
│   │
│   ├── requirements.txt       # Python dependencies
│   ├── Dockerfile
│   └── alembic/              # Database migrations
│       ├── versions/
│       └── alembic.ini
│
├── frontend/                  # React Frontend
│   ├── public/
│   │   ├── index.html
│   │   └── favicon.ico
│   │
│   ├── src/
│   │   ├── components/        # React components
│   │   │   ├── common/        # Reusable components
│   │   │   ├── chat/          # Chat interface components
│   │   │   ├── dashboard/     # Dashboard components
│   │   │   └── auth/          # Authentication components
│   │   │
│   │   ├── pages/             # Page components
│   │   │   ├── HomePage.tsx
│   │   │   ├── ChatPage.tsx
│   │   │   ├── DashboardPage.tsx
│   │   │   └── AuthPage.tsx
│   │   │
│   │   ├── hooks/             # Custom React hooks
│   │   │   ├── useAuth.ts
│   │   │   ├── useChat.ts
│   │   │   └── useFinancial.ts
│   │   │
│   │   ├── services/          # API services
│   │   │   ├── api.ts
│   │   │   ├── auth.ts
│   │   │   └── chat.ts
│   │   │
│   │   ├── types/             # TypeScript types
│   │   │   ├── auth.ts
│   │   │   ├── chat.ts
│   │   │   └── financial.ts
│   │   │
│   │   ├── utils/             # Utility functions
│   │   │   ├── constants.ts
│   │   │   └── helpers.ts
│   │   │
│   │   ├── styles/            # Global styles
│   │   │   └── globals.css
│   │   │
│   │   ├── App.tsx
│   │   ├── index.tsx
│   │   └── routes.tsx
│   │
│   ├── package.json
│   ├── tsconfig.json
│   ├── tailwind.config.js
│   └── Dockerfile
│
├── data/                      # Data and knowledge base
│   ├── financial_documents/   # RAG knowledge base
│   ├── sample_data/          # Sample datasets
│   └── embeddings/           # Vector embeddings storage
│
├── scripts/                   # Utility scripts
│   ├── setup.py             # Project setup script
│   ├── populate_knowledge_base.py
│   └── generate_sample_data.py
│
└── docs/                     # Documentation
    ├── api_documentation.md
    ├── deployment_guide.md
    └── user_guide.md
```

## Key Components Explanation

### Backend Components

- **FastAPI App**: High-performance async API with automatic documentation
- **RAG System**: ChromaDB vector store with LangChain for intelligent retrieval
- **AI Integration**: OpenAI GPT-4 for natural language generation
- **Security**: JWT authentication with password hashing
- **Database**: PostgreSQL for structured data, ChromaDB for vectors

### Frontend Components

- **React Components**: Modular, reusable UI components
- **TypeScript**: Type-safe development with better code quality
- **Tailwind CSS**: Utility-first CSS framework for rapid UI development
- **State Management**: React hooks and context for state management

### Data Layer

- **Knowledge Base**: Financial documents and data for RAG
- **Vector Storage**: Embedded financial knowledge for semantic search
- **User Data**: Secure storage of personal financial information
