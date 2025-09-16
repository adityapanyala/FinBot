"""
User Personalization Engine
Creates personalized financial advice based on user's financial decisions and profile
"""

import logging
from typing import Dict, List, Any, Optional
from datetime import datetime

from app.models.user import User
from app.models.financial_profile import FinancialProfile
from app.models.chat import ChatMessage, MessageType

logger = logging.getLogger(__name__)


class UserPersonalizationEngine:
    """Engine for creating personalized financial experiences"""
    
    @staticmethod
    async def build_user_financial_persona(user: User) -> Dict[str, Any]:
        """Build comprehensive financial persona for personalization"""
        
        try:
            # Get financial profile
            financial_profile = await FinancialProfile.find_one({"user_id": str(user.id)})
            
            # Get user's chat history for behavioral insights
            chat_messages = await ChatMessage.find(
                {"user_id": str(user.id), "message_type": MessageType.USER}
            ).sort("-created_at").limit(50).to_list()
            
            # Build persona
            persona = {
                "basic_info": UserPersonalizationEngine._extract_basic_info(user),
                "financial_profile": UserPersonalizationEngine._extract_financial_info(financial_profile),
                "behavioral_insights": UserPersonalizationEngine._analyze_chat_behavior(chat_messages),
                "indian_context": UserPersonalizationEngine._determine_indian_context(user, financial_profile),
                "risk_profile": UserPersonalizationEngine._determine_risk_profile(user, financial_profile),
                "life_stage": UserPersonalizationEngine._determine_life_stage(user, financial_profile),
                "personalization_tags": []
            }
            
            # Generate personalization tags
            persona["personalization_tags"] = UserPersonalizationEngine._generate_personalization_tags(persona)
            
            logger.info(f"Built financial persona for user {user.id}")
            return persona
            
        except Exception as e:
            logger.error(f"Error building user persona: {e}")
            return UserPersonalizationEngine._get_default_persona()
    
    @staticmethod
    def _extract_basic_info(user: User) -> Dict[str, Any]:
        """Extract basic user information"""
        return {
            "age": user.age,
            "location": user.location,
            "risk_tolerance": user.risk_tolerance,
            "investment_experience": user.investment_experience,
            "financial_goals": user.financial_goals or [],
            "account_age_days": (datetime.utcnow() - user.created_at).days if user.created_at else 0
        }
    
    @staticmethod
    def _extract_financial_info(financial_profile: Optional[FinancialProfile]) -> Dict[str, Any]:
        """Extract financial profile information"""
        if not financial_profile:
            return {"profile_exists": False}
        
        return {
            "profile_exists": True,
            "monthly_income": financial_profile.monthly_income,
            "net_worth": financial_profile.net_worth,
            "savings_rate": financial_profile.savings_rate,
            "debt_to_income_ratio": financial_profile.debt_to_income_ratio,
            "emergency_fund_months": financial_profile.emergency_fund_months,
            "credit_score": financial_profile.credit_score,
            "investment_balance": financial_profile.investment_balance,
            "has_debt": (financial_profile.debt_balance or 0) > 0,
            "is_complete": financial_profile.is_complete
        }
    
    @staticmethod
    def _analyze_chat_behavior(chat_messages: List[ChatMessage]) -> Dict[str, Any]:
        """Analyze user's chat behavior for insights"""
        if not chat_messages:
            return {"total_messages": 0, "topics_discussed": [], "engagement_level": "new"}
        
        # Extract topics from messages
        topics_discussed = []
        question_patterns = []
        
        for message in chat_messages:
            content = message.content.lower()
            
            # Identify topics
            if any(word in content for word in ["emergency", "fund", "savings"]):
                topics_discussed.append("emergency_planning")
            if any(word in content for word in ["invest", "stock", "mutual", "sip"]):
                topics_discussed.append("investments")
            if any(word in content for word in ["tax", "80c", "deduction"]):
                topics_discussed.append("tax_planning")
            if any(word in content for word in ["loan", "debt", "emi"]):
                topics_discussed.append("debt_management")
            if any(word in content for word in ["retirement", "pension", "nps", "epf"]):
                topics_discussed.append("retirement")
            if any(word in content for word in ["insurance", "health", "term"]):
                topics_discussed.append("insurance")
            if any(word in content for word in ["budget", "expense", "spending"]):
                topics_discussed.append("budgeting")
            if any(word in content for word in ["property", "home", "real estate"]):
                topics_discussed.append("real_estate")
        
        # Remove duplicates
        topics_discussed = list(set(topics_discussed))
        
        # Determine engagement level
        message_count = len(chat_messages)
        if message_count > 20:
            engagement_level = "high"
        elif message_count > 5:
            engagement_level = "medium"
        else:
            engagement_level = "low"
        
        return {
            "total_messages": message_count,
            "topics_discussed": topics_discussed,
            "engagement_level": engagement_level,
            "primary_interests": topics_discussed[:3] if topics_discussed else []
        }
    
    @staticmethod
    def _determine_indian_context(user: User, financial_profile: Optional[FinancialProfile]) -> Dict[str, Any]:
        """Determine Indian-specific context"""
        # Default to Indian context (can be enhanced with location detection)
        location = user.location or ""
        is_indian_location = any(city in location.lower() for city in [
            "mumbai", "delhi", "bangalore", "hyderabad", "chennai", "kolkata", 
            "pune", "ahmedabad", "surat", "jaipur", "lucknow", "kanpur", "nagpur",
            "india", "indian"
        ]) or not location  # Default to Indian if no location specified
        
        # Determine tax bracket (Indian context)
        tax_bracket = "unknown"
        if financial_profile and financial_profile.monthly_income:
            annual_income = financial_profile.monthly_income * 12
            if annual_income <= 250000:
                tax_bracket = "0%"
            elif annual_income <= 500000:
                tax_bracket = "5%"
            elif annual_income <= 1000000:
                tax_bracket = "20%"
            else:
                tax_bracket = "30%"
        
        # Determine city tier
        city_tier = "tier_1"  # Default
        if location:
            tier_1_cities = ["mumbai", "delhi", "bangalore", "hyderabad", "chennai", "kolkata", "pune", "ahmedabad"]
            tier_2_cities = ["surat", "jaipur", "lucknow", "kanpur", "nagpur", "indore", "bhopal", "coimbatore"]
            
            if any(city in location.lower() for city in tier_1_cities):
                city_tier = "tier_1"
            elif any(city in location.lower() for city in tier_2_cities):
                city_tier = "tier_2"
            else:
                city_tier = "tier_3"
        
        return {
            "is_indian_context": is_indian_location,
            "tax_bracket": tax_bracket,
            "city_tier": city_tier,
            "location": location,
            "currency": "INR",
            "financial_year": "april_march"
        }
    
    @staticmethod
    def _determine_risk_profile(user: User, financial_profile: Optional[FinancialProfile]) -> Dict[str, Any]:
        """Determine user's risk profile"""
        risk_tolerance = user.risk_tolerance or "moderate"
        investment_experience = user.investment_experience or "beginner"
        age = user.age or 30
        
        # Calculate risk score (0-100)
        risk_score = 50  # Default moderate
        
        # Age factor
        if age < 30:
            risk_score += 20
        elif age < 40:
            risk_score += 10
        elif age > 50:
            risk_score -= 15
        elif age > 60:
            risk_score -= 30
        
        # Risk tolerance factor
        if risk_tolerance == "conservative":
            risk_score -= 20
        elif risk_tolerance == "aggressive":
            risk_score += 20
        
        # Experience factor
        if investment_experience == "beginner":
            risk_score -= 10
        elif investment_experience == "advanced":
            risk_score += 10
        
        # Financial stability factor
        if financial_profile:
            if financial_profile.emergency_fund_months and financial_profile.emergency_fund_months >= 6:
                risk_score += 10
            if financial_profile.debt_to_income_ratio and financial_profile.debt_to_income_ratio > 40:
                risk_score -= 15
        
        # Normalize score
        risk_score = max(0, min(100, risk_score))
        
        return {
            "risk_score": risk_score,
            "risk_tolerance": risk_tolerance,
            "investment_experience": investment_experience,
            "recommended_equity_allocation": min(90, max(20, risk_score)),
            "can_handle_volatility": risk_score > 60
        }
    
    @staticmethod
    def _determine_life_stage(user: User, financial_profile: Optional[FinancialProfile]) -> Dict[str, Any]:
        """Determine user's life stage for targeted advice"""
        age = user.age or 30
        
        # Basic life stage
        if age < 25:
            stage = "early_career"
        elif age < 35:
            stage = "career_building"
        elif age < 45:
            stage = "family_growth"
        elif age < 55:
            stage = "peak_earning"
        elif age < 65:
            stage = "pre_retirement"
        else:
            stage = "retirement"
        
        # Financial goals indicate life priorities
        goals = user.financial_goals or []
        has_home_goal = any("home" in goal.lower() or "house" in goal.lower() for goal in goals)
        has_family_goal = any("child" in goal.lower() or "education" in goal.lower() or "marriage" in goal.lower() for goal in goals)
        has_retirement_goal = any("retirement" in goal.lower() or "pension" in goal.lower() for goal in goals)
        
        return {
            "life_stage": stage,
            "age": age,
            "has_home_goal": has_home_goal,
            "has_family_goal": has_family_goal,
            "has_retirement_goal": has_retirement_goal,
            "priority_goals": goals[:3] if goals else []
        }
    
    @staticmethod
    def _generate_personalization_tags(persona: Dict[str, Any]) -> List[str]:
        """Generate tags for personalized content filtering"""
        tags = []
        
        # Basic tags
        if persona["indian_context"]["is_indian_context"]:
            tags.append("indian_context")
        
        # Life stage tags
        tags.append(f"life_stage_{persona['life_stage']['life_stage']}")
        
        # Risk profile tags
        risk_score = persona["risk_profile"]["risk_score"]
        if risk_score > 70:
            tags.append("high_risk_tolerance")
        elif risk_score < 30:
            tags.append("low_risk_tolerance")
        else:
            tags.append("moderate_risk_tolerance")
        
        # Experience tags
        experience = persona["basic_info"]["investment_experience"]
        tags.append(f"experience_{experience}")
        
        # Financial status tags
        if persona["financial_profile"]["profile_exists"]:
            net_worth = persona["financial_profile"]["net_worth"]
            monthly_income = persona["financial_profile"]["monthly_income"]
            
            if monthly_income and monthly_income > 100000:
                tags.append("high_income")
            elif monthly_income and monthly_income < 30000:
                tags.append("low_income")
            else:
                tags.append("middle_income")
        
        # Behavioral tags
        behavioral = persona["behavioral_insights"]
        if "investments" in behavioral["primary_interests"]:
            tags.append("investment_focused")
        if "tax_planning" in behavioral["primary_interests"]:
            tags.append("tax_conscious")
        if "debt_management" in behavioral["primary_interests"]:
            tags.append("debt_concerned")
        
        # City tier tags
        tags.append(f"city_{persona['indian_context']['city_tier']}")
        
        return tags
    
    @staticmethod
    def _get_default_persona() -> Dict[str, Any]:
        """Return default persona when user data is insufficient"""
        return {
            "basic_info": {"age": 30, "risk_tolerance": "moderate", "investment_experience": "beginner"},
            "financial_profile": {"profile_exists": False},
            "behavioral_insights": {"total_messages": 0, "topics_discussed": [], "engagement_level": "new"},
            "indian_context": {"is_indian_context": True, "tax_bracket": "unknown", "city_tier": "tier_1"},
            "risk_profile": {"risk_score": 50, "risk_tolerance": "moderate"},
            "life_stage": {"life_stage": "career_building", "age": 30},
            "personalization_tags": ["indian_context", "moderate_risk_tolerance", "experience_beginner"]
        }
    
    @staticmethod
    def create_personalized_prompt_context(persona: Dict[str, Any], user_query: str) -> str:
        """Create personalized context for AI prompt"""
        context_parts = []
        
        # Indian context
        if persona["indian_context"]["is_indian_context"]:
            context_parts.append(f"""
IMPORTANT: This user is in India. Always provide advice in Indian context:
- Use Indian Rupees (₹) for all amounts
- Reference Indian investment options (PPF, EPF, ELSS, NSC, etc.)
- Consider Indian tax laws (Section 80C, 80D, etc.)
- Mention Indian financial institutions and regulations
- Consider Indian cultural and family factors in financial planning
""")
        
        # User profile context
        basic_info = persona["basic_info"]
        if basic_info["age"]:
            context_parts.append(f"User age: {basic_info['age']} years")
        
        context_parts.append(f"Risk tolerance: {basic_info['risk_tolerance']}")
        context_parts.append(f"Investment experience: {basic_info['investment_experience']}")
        
        # Financial situation
        financial = persona["financial_profile"]
        if financial["profile_exists"]:
            context_parts.append(f"Monthly income: ₹{financial.get('monthly_income', 'Not specified')}")
            if financial.get("net_worth"):
                context_parts.append(f"Net worth: ₹{financial['net_worth']:,.0f}")
            if financial.get("savings_rate"):
                context_parts.append(f"Current savings rate: {financial['savings_rate']:.1f}%")
        
        # Life stage specific advice
        life_stage = persona["life_stage"]["life_stage"]
        stage_advice = {
            "early_career": "Focus on building emergency fund, starting SIPs, and taking term insurance.",
            "career_building": "Consider home purchase planning, increasing investments, and tax-saving instruments.",
            "family_growth": "Plan for children's education, adequate life insurance, and wealth accumulation.",
            "peak_earning": "Maximize savings, diversify investments, and prepare for retirement.",
            "pre_retirement": "Reduce risk, plan withdrawal strategy, and ensure adequate healthcare coverage.",
            "retirement": "Focus on capital preservation and regular income generation."
        }
        
        context_parts.append(f"Life stage guidance: {stage_advice.get(life_stage, '')}")
        
        # Behavioral insights
        behavioral = persona["behavioral_insights"]
        if behavioral["primary_interests"]:
            context_parts.append(f"User has shown interest in: {', '.join(behavioral['primary_interests'])}")
        
        # Tax bracket specific advice
        indian_context = persona["indian_context"]
        if indian_context["tax_bracket"] != "unknown":
            context_parts.append(f"Tax bracket: {indian_context['tax_bracket']} - optimize tax-saving investments accordingly")
        
        return "\n".join(context_parts)


# Global personalization engine instance
personalization_engine = UserPersonalizationEngine()
