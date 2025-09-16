"""
Portfolio Management API Routes
"""

from fastapi import APIRouter, Depends, HTTPException, status
from typing import List
import logging
from datetime import datetime, timedelta
import random

from app.core.security import get_current_user
from app.models.user import User
from app.models.portfolio import Investment, PortfolioSummary, Goal, Transaction
from app.schemas.portfolio import (
    InvestmentCreate, InvestmentUpdate, InvestmentResponse,
    PortfolioSummaryResponse, GoalCreate, GoalUpdate, GoalResponse,
    TransactionCreate, TransactionResponse, DashboardData, PortfolioAnalytics
)

router = APIRouter()
logger = logging.getLogger(__name__)


@router.get("/dashboard", response_model=DashboardData)
async def get_dashboard_data(current_user: User = Depends(get_current_user)):
    """Get complete dashboard data"""
    try:
        # Get or create portfolio summary
        portfolio_summary = await PortfolioSummary.find_one({"user_id": str(current_user.id)})
        if not portfolio_summary:
            portfolio_summary = PortfolioSummary(
                user_id=str(current_user.id),
                total_invested=0.0,
                current_value=0.0,
                total_gains=0.0,
                total_returns_percentage=0.0
            )
            await portfolio_summary.insert()
        
        # Get recent investments
        investments = await Investment.find(
            {"user_id": str(current_user.id)}
        ).sort("-purchase_date").limit(5).to_list()
        
        # Get goals
        goals = await Goal.find({"user_id": str(current_user.id)}).to_list()
        
        # Get recent transactions
        transactions = await Transaction.find(
            {"user_id": str(current_user.id)}
        ).sort("-transaction_date").limit(10).to_list()
        
        # Generate mock performance data
        performance_chart = []
        base_date = datetime.now() - timedelta(days=365)
        for i in range(12):
            month_date = base_date + timedelta(days=30 * i)
            performance_chart.append({
                "month": month_date.strftime("%b %Y"),
                "value": portfolio_summary.total_invested * (1 + random.uniform(-0.1, 0.2))
            })
        
        # Generate asset allocation data
        asset_allocation_chart = [
            {"type": "Equity", "percentage": 60, "value": portfolio_summary.current_value * 0.6},
            {"type": "Debt", "percentage": 25, "value": portfolio_summary.current_value * 0.25},
            {"type": "Gold", "percentage": 10, "value": portfolio_summary.current_value * 0.1},
            {"type": "Cash", "percentage": 5, "value": portfolio_summary.current_value * 0.05}
        ]
        
        # Convert to response schemas
        portfolio_dict = portfolio_summary.model_dump()
        portfolio_dict["id"] = str(portfolio_summary.id)
        
        investment_responses = []
        for inv in investments:
            inv_dict = inv.model_dump()
            inv_dict["id"] = str(inv.id)
            investment_responses.append(InvestmentResponse(**inv_dict))
        
        goal_responses = []
        for goal in goals:
            goal_dict = goal.model_dump()
            goal_dict["id"] = str(goal.id)
            goal_dict["progress_percentage"] = (goal.current_amount / goal.target_amount * 100) if goal.target_amount > 0 else 0
            goal_responses.append(GoalResponse(**goal_dict))
        
        transaction_responses = []
        for txn in transactions:
            txn_dict = txn.model_dump()
            txn_dict["id"] = str(txn.id)
            transaction_responses.append(TransactionResponse(**txn_dict))
        
        return DashboardData(
            portfolio_summary=PortfolioSummaryResponse(**portfolio_dict),
            recent_investments=investment_responses,
            goals=goal_responses,
            recent_transactions=transaction_responses,
            performance_chart=performance_chart,
            asset_allocation_chart=asset_allocation_chart
        )
        
    except Exception as e:
        logger.error(f"Error getting dashboard data: {e}", exc_info=True)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to get dashboard data"
        )


@router.get("/analytics", response_model=PortfolioAnalytics)
async def get_portfolio_analytics(current_user: User = Depends(get_current_user)):
    """Get detailed portfolio analytics"""
    try:
        portfolio_summary = await PortfolioSummary.find_one({"user_id": str(current_user.id)})
        if not portfolio_summary:
            # Return empty analytics for new users
            return PortfolioAnalytics(
                total_invested=0.0,
                current_value=0.0,
                total_returns=0.0,
                returns_percentage=0.0,
                monthly_growth=[],
                top_performers=[],
                asset_allocation=[],
                sector_allocation=[],
                investment_timeline=[]
            )
        
        investments = await Investment.find({"user_id": str(current_user.id)}).to_list()
        
        # Generate monthly growth data
        monthly_growth = []
        for i in range(12):
            month_date = datetime.now() - timedelta(days=30 * (11 - i))
            growth = portfolio_summary.total_invested * (1 + random.uniform(0.05, 0.15))
            monthly_growth.append({
                "month": month_date.strftime("%b"),
                "value": round(growth, 2),
                "growth": round(random.uniform(-5, 15), 2)
            })
        
        # Top performers
        top_performers = []
        for inv in investments[:5]:
            returns = random.uniform(-10, 25)
            top_performers.append({
                "name": inv.name,
                "returns": round(returns, 2),
                "value": round(inv.invested_amount * (1 + returns/100), 2)
            })
        
        # Asset allocation
        asset_allocation = [
            {"type": "Large Cap Equity", "percentage": 35, "value": portfolio_summary.current_value * 0.35},
            {"type": "Mid Cap Equity", "percentage": 20, "value": portfolio_summary.current_value * 0.20},
            {"type": "Small Cap Equity", "percentage": 10, "value": portfolio_summary.current_value * 0.10},
            {"type": "Debt Funds", "percentage": 20, "value": portfolio_summary.current_value * 0.20},
            {"type": "Gold", "percentage": 10, "value": portfolio_summary.current_value * 0.10},
            {"type": "International", "percentage": 5, "value": portfolio_summary.current_value * 0.05}
        ]
        
        # Sector allocation
        sector_allocation = [
            {"sector": "Technology", "percentage": 25},
            {"sector": "Financial Services", "percentage": 20},
            {"sector": "Healthcare", "percentage": 15},
            {"sector": "Consumer Goods", "percentage": 12},
            {"sector": "Energy", "percentage": 10},
            {"sector": "Others", "percentage": 18}
        ]
        
        # Investment timeline
        investment_timeline = []
        for inv in investments:
            investment_timeline.append({
                "date": inv.purchase_date.strftime("%Y-%m-%d"),
                "name": inv.name,
                "amount": inv.invested_amount,
                "type": inv.investment_type
            })
        
        return PortfolioAnalytics(
            total_invested=portfolio_summary.total_invested,
            current_value=portfolio_summary.current_value,
            total_returns=portfolio_summary.total_gains,
            returns_percentage=portfolio_summary.total_returns_percentage,
            monthly_growth=monthly_growth,
            top_performers=top_performers,
            asset_allocation=asset_allocation,
            sector_allocation=sector_allocation,
            investment_timeline=sorted(investment_timeline, key=lambda x: x["date"])
        )
        
    except Exception as e:
        logger.error(f"Error getting portfolio analytics: {e}", exc_info=True)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to get portfolio analytics"
        )


@router.post("/investments", response_model=InvestmentResponse)
async def create_investment(
    investment_data: InvestmentCreate,
    current_user: User = Depends(get_current_user)
):
    """Create a new investment"""
    try:
        investment = Investment(
            user_id=str(current_user.id),
            **investment_data.model_dump()
        )
        
        # Calculate current value (mock for now)
        price_change = random.uniform(0.9, 1.3)
        investment.current_price = investment.purchase_price * price_change
        investment.current_value = investment.quantity * investment.current_price
        investment.gains_losses = investment.current_value - investment.invested_amount
        investment.returns_percentage = (investment.gains_losses / investment.invested_amount) * 100
        
        await investment.insert()
        
        # Update portfolio summary
        await update_portfolio_summary(str(current_user.id))
        
        inv_dict = investment.model_dump()
        inv_dict["id"] = str(investment.id)
        return InvestmentResponse(**inv_dict)
        
    except Exception as e:
        logger.error(f"Error creating investment: {e}", exc_info=True)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to create investment"
        )


@router.get("/investments", response_model=List[InvestmentResponse])
async def get_investments(current_user: User = Depends(get_current_user)):
    """Get all investments for current user"""
    try:
        investments = await Investment.find({"user_id": str(current_user.id)}).to_list()
        
        responses = []
        for inv in investments:
            inv_dict = inv.model_dump()
            inv_dict["id"] = str(inv.id)
            responses.append(InvestmentResponse(**inv_dict))
        
        return responses
        
    except Exception as e:
        logger.error(f"Error getting investments: {e}", exc_info=True)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to get investments"
        )


@router.post("/goals", response_model=GoalResponse)
async def create_goal(
    goal_data: GoalCreate,
    current_user: User = Depends(get_current_user)
):
    """Create a new financial goal"""
    try:
        goal = Goal(
            user_id=str(current_user.id),
            **goal_data.model_dump()
        )
        await goal.insert()
        
        goal_dict = goal.model_dump()
        goal_dict["id"] = str(goal.id)
        goal_dict["progress_percentage"] = 0.0
        return GoalResponse(**goal_dict)
        
    except Exception as e:
        logger.error(f"Error creating goal: {e}", exc_info=True)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to create goal"
        )


@router.get("/goals", response_model=List[GoalResponse])
async def get_goals(current_user: User = Depends(get_current_user)):
    """Get all goals for current user"""
    try:
        goals = await Goal.find({"user_id": str(current_user.id)}).to_list()
        
        responses = []
        for goal in goals:
            goal_dict = goal.model_dump()
            goal_dict["id"] = str(goal.id)
            goal_dict["progress_percentage"] = (goal.current_amount / goal.target_amount * 100) if goal.target_amount > 0 else 0
            responses.append(GoalResponse(**goal_dict))
        
        return responses
        
    except Exception as e:
        logger.error(f"Error getting goals: {e}", exc_info=True)
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to get goals"
        )


async def update_portfolio_summary(user_id: str):
    """Update portfolio summary based on current investments"""
    try:
        investments = await Investment.find({"user_id": user_id}).to_list()
        
        total_invested = sum(inv.invested_amount for inv in investments)
        current_value = sum(inv.current_value or inv.invested_amount for inv in investments)
        total_gains = current_value - total_invested
        total_returns_percentage = (total_gains / total_invested * 100) if total_invested > 0 else 0
        
        # Asset allocation
        asset_allocation = {}
        for inv in investments:
            inv_type = inv.investment_type
            asset_allocation[inv_type] = asset_allocation.get(inv_type, 0) + inv.invested_amount
        
        # Convert to percentages
        for inv_type in asset_allocation:
            asset_allocation[inv_type] = (asset_allocation[inv_type] / total_invested * 100) if total_invested > 0 else 0
        
        # Update or create portfolio summary
        portfolio_summary = await PortfolioSummary.find_one({"user_id": user_id})
        if portfolio_summary:
            portfolio_summary.total_invested = total_invested
            portfolio_summary.current_value = current_value
            portfolio_summary.total_gains = total_gains
            portfolio_summary.total_returns_percentage = total_returns_percentage
            portfolio_summary.asset_allocation = asset_allocation
            portfolio_summary.last_updated = datetime.utcnow()
            await portfolio_summary.save()
        else:
            portfolio_summary = PortfolioSummary(
                user_id=user_id,
                total_invested=total_invested,
                current_value=current_value,
                total_gains=total_gains,
                total_returns_percentage=total_returns_percentage,
                asset_allocation=asset_allocation
            )
            await portfolio_summary.insert()
            
    except Exception as e:
        logger.error(f"Error updating portfolio summary: {e}", exc_info=True)
