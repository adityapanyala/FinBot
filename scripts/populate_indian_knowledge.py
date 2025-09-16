"""
Script to populate the RAG knowledge base with Indian financial knowledge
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
from backend.app.core.indian_financial_knowledge import INDIAN_FINANCIAL_KNOWLEDGE


async def populate_comprehensive_knowledge_base():
    """Populate the RAG system with both global and Indian financial knowledge"""
    
    print("🚀 Starting comprehensive knowledge base population...")
    
    try:
        # Initialize RAG system
        print("📚 Initializing RAG system...")
        await rag_system.initialize()
        
        # Combine global and Indian knowledge
        all_knowledge = FINANCIAL_KNOWLEDGE_BASE + INDIAN_FINANCIAL_KNOWLEDGE
        
        # Add all financial documents
        print(f"📄 Adding {len(all_knowledge)} financial documents...")
        print(f"   - Global knowledge: {len(FINANCIAL_KNOWLEDGE_BASE)} documents")
        print(f"   - Indian knowledge: {len(INDIAN_FINANCIAL_KNOWLEDGE)} documents")
        
        rag_system.add_documents(all_knowledge)
        
        # Verify population
        stats = rag_system.get_collection_stats()
        print(f"✅ Knowledge base populated successfully!")
        print(f"📊 Stats: {stats}")
        
        # Test Indian-specific search functionality
        print("\n🔍 Testing Indian-specific search functionality...")
        indian_test_queries = [
            "How much should I invest in PPF for tax saving?",
            "What is the difference between ELSS and NSC?",
            "How does Section 80C tax deduction work?",
            "Should I invest in EPF or mutual funds?",
            "What are the best investment options in India?",
            "How to plan for retirement with NPS?",
            "What is UPI and how does it work?",
            "Which health insurance is best in India?"
        ]
        
        for query in indian_test_queries:
            results = rag_system.search_knowledge(query, n_results=2)
            print(f"\nQuery: '{query}'")
            print(f"Results: {len(results)} documents found")
            if results:
                top_result = results[0]
                print(f"Top result: {top_result['metadata']['title']}")
                print(f"Source: {top_result['metadata']['source']}")
                print(f"Relevance score: {top_result['relevance_score']:.3f}")
                if 'personalized_score' in top_result:
                    print(f"Personalized score: {top_result['personalized_score']:.3f}")
        
        # Test personalization with mock Indian user
        print("\n👤 Testing personalization for Indian user...")
        mock_indian_persona = {
            "indian_context": {"is_indian_context": True, "tax_bracket": "20%", "city_tier": "tier_1"},
            "behavioral_insights": {"primary_interests": ["tax_planning", "investments"], "engagement_level": "medium"},
            "life_stage": {"life_stage": "career_building", "age": 30},
            "risk_profile": {"risk_tolerance": "moderate", "risk_score": 60}
        }
        
        test_query = "How should I save for taxes?"
        personalized_results = rag_system.search_knowledge(
            test_query, 
            n_results=3, 
            user_persona=mock_indian_persona
        )
        
        print(f"\nPersonalized search for: '{test_query}'")
        for i, result in enumerate(personalized_results):
            print(f"{i+1}. {result['metadata']['title']} (Source: {result['metadata']['source']})")
            print(f"   Relevance: {result['relevance_score']:.3f}, Personalized: {result['personalized_score']:.3f}")
        
        print("\n🎉 Indian knowledge base setup complete!")
        print("The RAG system now contains comprehensive Indian financial knowledge.")
        
    except Exception as e:
        print(f"❌ Error populating knowledge base: {e}")
        raise


if __name__ == "__main__":
    asyncio.run(populate_comprehensive_knowledge_base())
