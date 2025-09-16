"""
Portfolio Management Models
"""

from beanie import Document
from pydantic import BaseModel, Field
from typing import List, Optional, Dict, Any
from datetime import datetime
from enum import Enum


class InvestmentType(str, Enum):
    """Types of investments"""
    MUTUAL_FUND = "mutual_fund"
    STOCK = "stock"
    BOND = "bond"
    FD = "fixed_deposit"
    PPF = "ppf"
    ELSS = "elss"
    NSC = "nsc"
    REAL_ESTATE = "real_estate"
    GOLD = "gold"
    CRYPTO = "crypto"
    OTHER = "other"


class InvestmentStatus(str, Enum):
    """Investment status"""
    ACTIVE = "active"
    SOLD = "sold"
    MATURED = "matured"
    SUSPENDED = "suspended"


class Investment(Document):
    """Individual investment record"""
    user_id: str
    name: str  # Investment name (e.g., "HDFC Top 100 Fund")
    symbol: Optional[str] = None  # Stock symbol or fund code
    investment_type: InvestmentType
    category: Optional[str] = None  # Large Cap, Mid Cap, Debt, etc.
    
    # Financial details
    purchase_price: float
    current_price: Optional[float] = None
    quantity: float  # Units or shares
    invested_amount: float
    current_value: Optional[float] = None
    
    # Dates
    purchase_date: datetime
    last_updated: datetime = Field(default_factory=datetime.utcnow)
    maturity_date: Optional[datetime] = None
    
    # Performance
    gains_losses: Optional[float] = None  # Absolute gain/loss
    returns_percentage: Optional[float] = None
    
    # Additional info
    status: InvestmentStatus = InvestmentStatus.ACTIVE
    platform: Optional[str] = None  # Zerodha, Groww, etc.
    notes: Optional[str] = None
    
    class Settings:
        name = "investments"


class PortfolioSummary(Document):
    """User's portfolio summary"""
    user_id: str = Field(unique=True)
    
    # Total values
    total_invested: float = 0.0
    current_value: float = 0.0
    total_gains: float = 0.0
    total_returns_percentage: float = 0.0
    
    # Asset allocation
    asset_allocation: Dict[str, float] = Field(default_factory=dict)  # Type -> percentage
    
    # Performance metrics
    best_performer: Optional[str] = None
    worst_performer: Optional[str] = None
    monthly_sip: float = 0.0
    
    # Goals and targets
    target_portfolio_value: Optional[float] = None
    retirement_target: Optional[float] = None
    
    # Last update
    last_updated: datetime = Field(default_factory=datetime.utcnow)
    
    class Settings:
        name = "portfolio_summaries"


class Goal(Document):
    """Financial goals"""
    user_id: str
    title: str
    description: Optional[str] = None
    target_amount: float
    current_amount: float = 0.0
    target_date: datetime
    priority: str = "medium"  # high, medium, low
    category: str  # retirement, house, education, etc.
    is_achieved: bool = False
    created_at: datetime = Field(default_factory=datetime.utcnow)
    
    class Settings:
        name = "financial_goals"


class Transaction(Document):
    """Investment transactions"""
    user_id: str
    investment_id: str  # Reference to Investment
    transaction_type: str  # buy, sell, dividend, bonus
    amount: float
    quantity: float
    price_per_unit: float
    transaction_date: datetime
    platform: Optional[str] = None
    charges: float = 0.0  # Brokerage, taxes, etc.
    notes: Optional[str] = None
    
    class Settings:
        name = "transactions"
