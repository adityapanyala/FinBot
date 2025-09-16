"""
Portfolio Management Schemas
"""

from pydantic import BaseModel, Field
from typing import List, Optional, Dict, Any
from datetime import datetime
from app.models.portfolio import InvestmentType, InvestmentStatus


class InvestmentCreate(BaseModel):
    """Schema for creating investment"""
    name: str
    symbol: Optional[str] = None
    investment_type: InvestmentType
    category: Optional[str] = None
    purchase_price: float
    quantity: float
    invested_amount: float
    purchase_date: datetime
    maturity_date: Optional[datetime] = None
    platform: Optional[str] = None
    notes: Optional[str] = None


class InvestmentUpdate(BaseModel):
    """Schema for updating investment"""
    name: Optional[str] = None
    current_price: Optional[float] = None
    quantity: Optional[float] = None
    status: Optional[InvestmentStatus] = None
    platform: Optional[str] = None
    notes: Optional[str] = None


class InvestmentResponse(BaseModel):
    """Schema for investment response"""
    id: str = Field(..., alias="_id")
    user_id: str
    name: str
    symbol: Optional[str] = None
    investment_type: InvestmentType
    category: Optional[str] = None
    purchase_price: float
    current_price: Optional[float] = None
    quantity: float
    invested_amount: float
    current_value: Optional[float] = None
    purchase_date: datetime
    last_updated: datetime
    maturity_date: Optional[datetime] = None
    gains_losses: Optional[float] = None
    returns_percentage: Optional[float] = None
    status: InvestmentStatus
    platform: Optional[str] = None
    notes: Optional[str] = None
    
    class Config:
        from_attributes = True
        populate_by_name = True


class PortfolioSummaryResponse(BaseModel):
    """Schema for portfolio summary response"""
    id: str = Field(..., alias="_id")
    user_id: str
    total_invested: float
    current_value: float
    total_gains: float
    total_returns_percentage: float
    asset_allocation: Dict[str, float]
    best_performer: Optional[str] = None
    worst_performer: Optional[str] = None
    monthly_sip: float
    target_portfolio_value: Optional[float] = None
    retirement_target: Optional[float] = None
    last_updated: datetime
    
    class Config:
        from_attributes = True
        populate_by_name = True


class GoalCreate(BaseModel):
    """Schema for creating goal"""
    title: str
    description: Optional[str] = None
    target_amount: float
    target_date: datetime
    priority: str = "medium"
    category: str


class GoalUpdate(BaseModel):
    """Schema for updating goal"""
    title: Optional[str] = None
    description: Optional[str] = None
    target_amount: Optional[float] = None
    current_amount: Optional[float] = None
    target_date: Optional[datetime] = None
    priority: Optional[str] = None
    is_achieved: Optional[bool] = None


class GoalResponse(BaseModel):
    """Schema for goal response"""
    id: str = Field(..., alias="_id")
    user_id: str
    title: str
    description: Optional[str] = None
    target_amount: float
    current_amount: float
    target_date: datetime
    priority: str
    category: str
    is_achieved: bool
    created_at: datetime
    progress_percentage: Optional[float] = None
    
    class Config:
        from_attributes = True
        populate_by_name = True


class TransactionCreate(BaseModel):
    """Schema for creating transaction"""
    investment_id: str
    transaction_type: str
    amount: float
    quantity: float
    price_per_unit: float
    transaction_date: datetime
    platform: Optional[str] = None
    charges: float = 0.0
    notes: Optional[str] = None


class TransactionResponse(BaseModel):
    """Schema for transaction response"""
    id: str = Field(..., alias="_id")
    user_id: str
    investment_id: str
    transaction_type: str
    amount: float
    quantity: float
    price_per_unit: float
    transaction_date: datetime
    platform: Optional[str] = None
    charges: float
    notes: Optional[str] = None
    
    class Config:
        from_attributes = True
        populate_by_name = True


class DashboardData(BaseModel):
    """Complete dashboard data"""
    portfolio_summary: PortfolioSummaryResponse
    recent_investments: List[InvestmentResponse]
    goals: List[GoalResponse]
    recent_transactions: List[TransactionResponse]
    performance_chart: List[Dict[str, Any]]
    asset_allocation_chart: List[Dict[str, Any]]


class PortfolioAnalytics(BaseModel):
    """Portfolio analytics data"""
    total_invested: float
    current_value: float
    total_returns: float
    returns_percentage: float
    monthly_growth: List[Dict[str, Any]]
    top_performers: List[Dict[str, Any]]
    asset_allocation: List[Dict[str, Any]]
    sector_allocation: List[Dict[str, Any]]
    investment_timeline: List[Dict[str, Any]]
