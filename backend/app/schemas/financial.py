"""
Financial Schemas
"""

from pydantic import BaseModel, Field, validator
from typing import Optional, List, Dict, Any
from datetime import datetime
from decimal import Decimal

from app.models.financial_profile import IncomeFrequency, ExpenseCategory


class FinancialGoalCreate(BaseModel):
    """Schema for creating a financial goal"""
    title: str = Field(..., min_length=1, max_length=200)
    description: Optional[str] = None
    target_amount: float = Field(..., gt=0)
    current_amount: float = Field(default=0.0, ge=0)
    target_date: Optional[datetime] = None
    priority: int = Field(default=1, ge=1, le=5)
    category: str = Field(...)


class FinancialGoalUpdate(BaseModel):
    """Schema for updating a financial goal"""
    title: Optional[str] = Field(None, min_length=1, max_length=200)
    description: Optional[str] = None
    target_amount: Optional[float] = Field(None, gt=0)
    current_amount: Optional[float] = Field(None, ge=0)
    target_date: Optional[datetime] = None
    priority: Optional[int] = Field(None, ge=1, le=5)
    category: Optional[str] = None
    is_active: Optional[bool] = None


class FinancialGoalResponse(BaseModel):
    """Schema for financial goal response"""
    id: str
    user_id: str
    title: str
    description: Optional[str] = None
    target_amount: float
    current_amount: float
    target_date: Optional[datetime] = None
    priority: int
    category: str
    is_active: bool
    is_completed: bool
    progress_percentage: float
    created_at: datetime
    updated_at: datetime
    completed_at: Optional[datetime] = None
    
    class Config:
        from_attributes = True


class FinancialProfileCreate(BaseModel):
    """Schema for creating financial profile"""
    monthly_income: Optional[float] = Field(None, ge=0)
    income_frequency: IncomeFrequency = IncomeFrequency.MONTHLY
    additional_income: Optional[float] = Field(default=0.0, ge=0)
    monthly_expenses: Optional[Dict[str, float]] = None
    savings_balance: Optional[float] = Field(default=0.0, ge=0)
    checking_balance: Optional[float] = Field(default=0.0, ge=0)
    investment_balance: Optional[float] = Field(default=0.0, ge=0)
    debt_balance: Optional[float] = Field(default=0.0, ge=0)
    credit_score: Optional[int] = Field(None, ge=300, le=850)
    risk_tolerance: str = Field(default="moderate")
    investment_timeline: Optional[str] = None
    preferred_investment_types: Optional[List[str]] = None
    emergency_fund_target: Optional[float] = Field(None, ge=0)
    retirement_contribution: Optional[float] = Field(default=0.0, ge=0)


class FinancialProfileUpdate(BaseModel):
    """Schema for updating financial profile"""
    monthly_income: Optional[float] = Field(None, ge=0)
    income_frequency: Optional[IncomeFrequency] = None
    additional_income: Optional[float] = Field(None, ge=0)
    monthly_expenses: Optional[Dict[str, float]] = None
    savings_balance: Optional[float] = Field(None, ge=0)
    checking_balance: Optional[float] = Field(None, ge=0)
    investment_balance: Optional[float] = Field(None, ge=0)
    debt_balance: Optional[float] = Field(None, ge=0)
    credit_score: Optional[int] = Field(None, ge=300, le=850)
    risk_tolerance: Optional[str] = None
    investment_timeline: Optional[str] = None
    preferred_investment_types: Optional[List[str]] = None
    emergency_fund_target: Optional[float] = Field(None, ge=0)
    retirement_contribution: Optional[float] = Field(None, ge=0)


class FinancialProfileResponse(BaseModel):
    """Schema for financial profile response"""
    id: str
    user_id: str
    monthly_income: Optional[float] = None
    income_frequency: IncomeFrequency
    additional_income: Optional[float] = None
    monthly_expenses: Dict[str, float]
    total_monthly_expenses: Optional[float] = None
    savings_balance: Optional[float] = None
    checking_balance: Optional[float] = None
    investment_balance: Optional[float] = None
    debt_balance: Optional[float] = None
    credit_score: Optional[int] = None
    risk_tolerance: str
    investment_timeline: Optional[str] = None
    preferred_investment_types: List[str]
    emergency_fund_target: Optional[float] = None
    retirement_contribution: Optional[float] = None
    debt_to_income_ratio: Optional[float] = None
    savings_rate: Optional[float] = None
    emergency_fund_months: Optional[float] = None
    net_worth: float
    last_updated: datetime
    is_complete: bool
    ai_insights: Optional[Dict[str, Any]] = None
    last_analysis_date: Optional[datetime] = None
    
    class Config:
        from_attributes = True


class FinancialSummary(BaseModel):
    """Schema for financial summary/dashboard"""
    net_worth: float
    monthly_income: Optional[float] = None
    monthly_expenses: Optional[float] = None
    monthly_surplus: Optional[float] = None
    savings_rate: Optional[float] = None
    debt_to_income_ratio: Optional[float] = None
    emergency_fund_months: Optional[float] = None
    credit_score: Optional[int] = None
    active_goals: int
    completed_goals: int
    total_goal_progress: float
