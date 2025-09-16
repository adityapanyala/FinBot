"""
Financial Profile Model
"""

from beanie import Document, Link
from pydantic import Field, validator
from typing import Optional, List, Dict, Any
from datetime import datetime
from decimal import Decimal
from enum import Enum

from app.models.user import User


class IncomeFrequency(str, Enum):
    WEEKLY = "weekly"
    BIWEEKLY = "biweekly"
    MONTHLY = "monthly"
    QUARTERLY = "quarterly"
    ANNUALLY = "annually"


class ExpenseCategory(str, Enum):
    HOUSING = "housing"
    TRANSPORTATION = "transportation"
    FOOD = "food"
    UTILITIES = "utilities"
    HEALTHCARE = "healthcare"
    ENTERTAINMENT = "entertainment"
    EDUCATION = "education"
    SAVINGS = "savings"
    DEBT = "debt"
    OTHER = "other"


class FinancialGoal(Document):
    """Individual financial goal"""
    
    user_id: str = Field(..., index=True)
    title: str = Field(..., min_length=1, max_length=200)
    description: Optional[str] = None
    
    # Goal specifics
    target_amount: float = Field(..., gt=0)
    current_amount: float = Field(default=0.0, ge=0)
    target_date: Optional[datetime] = None
    priority: int = Field(default=1, ge=1, le=5)  # 1 = highest priority
    
    # Goal category
    category: str = Field(...)  # e.g., "emergency_fund", "retirement", "vacation"
    
    # Status
    is_active: bool = Field(default=True)
    is_completed: bool = Field(default=False)
    
    # Timestamps
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)
    completed_at: Optional[datetime] = None
    
    @property
    def progress_percentage(self) -> float:
        """Calculate goal progress percentage"""
        if self.target_amount <= 0:
            return 0.0
        return min((self.current_amount / self.target_amount) * 100, 100.0)
    
    class Settings:
        name = "financial_goals"
        indexes = [
            "user_id",
            "category",
            "is_active",
            "priority"
        ]


class FinancialProfile(Document):
    """User's comprehensive financial profile"""
    
    user_id: str = Field(..., unique=True, index=True)
    
    # Income information
    monthly_income: Optional[float] = Field(default=None, ge=0)
    income_frequency: IncomeFrequency = Field(default=IncomeFrequency.MONTHLY)
    additional_income: Optional[float] = Field(default=0.0, ge=0)
    
    # Expense tracking
    monthly_expenses: Dict[ExpenseCategory, float] = Field(default_factory=dict)
    total_monthly_expenses: Optional[float] = Field(default=0.0, ge=0)
    
    # Assets and liabilities
    savings_balance: Optional[float] = Field(default=0.0, ge=0)
    checking_balance: Optional[float] = Field(default=0.0, ge=0)
    investment_balance: Optional[float] = Field(default=0.0, ge=0)
    debt_balance: Optional[float] = Field(default=0.0, ge=0)
    
    # Credit information
    credit_score: Optional[int] = Field(default=None, ge=300, le=850)
    
    # Investment preferences
    risk_tolerance: str = Field(default="moderate")  # conservative, moderate, aggressive
    investment_timeline: Optional[str] = None  # short_term, medium_term, long_term
    preferred_investment_types: List[str] = Field(default_factory=list)
    
    # Financial goals (references to FinancialGoal documents)
    emergency_fund_target: Optional[float] = Field(default=None, ge=0)
    retirement_contribution: Optional[float] = Field(default=0.0, ge=0)
    
    # Financial health metrics (calculated)
    debt_to_income_ratio: Optional[float] = Field(default=None, ge=0, le=100)
    savings_rate: Optional[float] = Field(default=None, ge=0, le=100)
    emergency_fund_months: Optional[float] = Field(default=None, ge=0)
    
    # Profile metadata
    last_updated: datetime = Field(default_factory=datetime.utcnow)
    is_complete: bool = Field(default=False)
    
    # AI insights and recommendations
    ai_insights: Optional[Dict[str, Any]] = Field(default_factory=dict)
    last_analysis_date: Optional[datetime] = None
    
    class Settings:
        name = "financial_profiles"
        indexes = [
            "user_id",
            "last_updated",
            "is_complete"
        ]
    
    @validator('debt_to_income_ratio', 'savings_rate', pre=True, always=True)
    def validate_percentages(cls, v):
        """Ensure percentages are within valid range"""
        if v is not None and (v < 0 or v > 100):
            raise ValueError('Percentage must be between 0 and 100')
        return v
    
    def calculate_financial_health_metrics(self):
        """Calculate key financial health metrics"""
        if self.monthly_income and self.monthly_income > 0:
            # Debt-to-income ratio
            if self.debt_balance:
                monthly_debt_payment = self.debt_balance * 0.03  # Assuming 3% monthly payment
                self.debt_to_income_ratio = (monthly_debt_payment / self.monthly_income) * 100
            
            # Savings rate
            if self.total_monthly_expenses:
                monthly_savings = self.monthly_income - self.total_monthly_expenses
                self.savings_rate = max((monthly_savings / self.monthly_income) * 100, 0)
            
            # Emergency fund months
            if self.savings_balance and self.total_monthly_expenses and self.total_monthly_expenses > 0:
                self.emergency_fund_months = self.savings_balance / self.total_monthly_expenses
    
    @property
    def net_worth(self) -> float:
        """Calculate net worth"""
        assets = (self.savings_balance or 0) + (self.checking_balance or 0) + (self.investment_balance or 0)
        liabilities = self.debt_balance or 0
        return assets - liabilities
    
    def __str__(self):
        return f"FinancialProfile(user_id={self.user_id}, net_worth=${self.net_worth:,.2f})"
