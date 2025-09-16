"""
Script to populate the RAG knowledge base with financial documents
"""

import asyncio
import sys
import os
from pathlib import Path

# Add project root to path
project_root = Path(__file__).parent.parent
sys.path.append(str(project_root))

from backend.app.core.rag_system import rag_system
from backend.app.core.financial_knowledge import FINANCIAL_KNOWLEDGE_BASE


async def populate_knowledge_base():
    """Populate the RAG system with financial knowledge"""
    
    print("🚀 Starting knowledge base population...")
    
    try:
        # Initialize RAG system
        print("📚 Initializing RAG system...")
        await rag_system.initialize()
        
        # Add financial documents
        print(f"📄 Adding {len(FINANCIAL_KNOWLEDGE_BASE)} financial documents...")
        rag_system.add_documents(FINANCIAL_KNOWLEDGE_BASE)
        
        # Verify population
        stats = rag_system.get_collection_stats()
        print(f"✅ Knowledge base populated successfully!")
        print(f"📊 Stats: {stats}")
        
        # Test search functionality
        print("\n🔍 Testing search functionality...")
        test_queries = [
            "How much should I save for emergency fund?",
            "What is diversification in investing?",
            "How to improve credit score?",
            "Best budgeting methods"
        ]
        
        for query in test_queries:
            results = rag_system.search_knowledge(query, n_results=2)
            print(f"\nQuery: '{query}'")
            print(f"Results: {len(results)} documents found")
            if results:
                print(f"Top result: {results[0]['metadata']['title']} (score: {results[0]['relevance_score']:.3f})")
        
    except Exception as e:
        print(f"❌ Error populating knowledge base: {e}")
        raise


if __name__ == "__main__":
    asyncio.run(populate_knowledge_base())
