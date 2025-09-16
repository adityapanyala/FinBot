"""
Financial API Routes
"""

from fastapi import APIRouter, Depends, HTTPException, status
from typing import List

from app.core.security import get_current_user
from app.models.user import User
from app.models.financial_profile import FinancialProfile, FinancialGoal
from app.schemas.financial import (
    FinancialProfileCreate, FinancialProfileResponse, FinancialProfileUpdate,
    FinancialGoalCreate, FinancialGoalResponse, FinancialGoalUpdate,
    FinancialSummary
)

router = APIRouter()


@router.get("/profile", response_model=FinancialProfileResponse)
async def get_financial_profile(current_user: User = Depends(get_current_user)):
    """Get user's financial profile"""
    
    profile = await FinancialProfile.find_one({"user_id": str(current_user.id)})
    if not profile:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Financial profile not found"
        )
    
    return FinancialProfileResponse(**profile.model_dump())


@router.post("/profile", response_model=FinancialProfileResponse)
async def create_financial_profile(
    profile_data: FinancialProfileCreate,
    current_user: User = Depends(get_current_user)
):
    """Create or update financial profile"""
    
    # Check if profile already exists
    existing_profile = await FinancialProfile.find_one({"user_id": str(current_user.id)})
    if existing_profile:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Financial profile already exists. Use PUT to update."
        )
    
    # Create new profile
    profile = FinancialProfile(
        user_id=str(current_user.id),
        **profile_data.model_dump()
    )
    
    # Calculate financial health metrics
    profile.calculate_financial_health_metrics()
    
    await profile.insert()
    return FinancialProfileResponse(**profile.model_dump())


@router.put("/profile", response_model=FinancialProfileResponse)
async def update_financial_profile(
    profile_update: FinancialProfileUpdate,
    current_user: User = Depends(get_current_user)
):
    """Update financial profile"""
    
    profile = await FinancialProfile.find_one({"user_id": str(current_user.id)})
    if not profile:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Financial profile not found"
        )
    
    # Update profile fields
    update_data = profile_update.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        if hasattr(profile, field):
            setattr(profile, field, value)
    
    # Recalculate financial health metrics
    profile.calculate_financial_health_metrics()
    
    await profile.save()
    return FinancialProfileResponse(**profile.model_dump())


@router.get("/goals", response_model=List[FinancialGoalResponse])
async def get_financial_goals(current_user: User = Depends(get_current_user)):
    """Get all financial goals for user"""
    
    goals = await FinancialGoal.find({"user_id": str(current_user.id)}).to_list()
    return [FinancialGoalResponse(**goal.model_dump()) for goal in goals]


@router.post("/goals", response_model=FinancialGoalResponse)
async def create_financial_goal(
    goal_data: FinancialGoalCreate,
    current_user: User = Depends(get_current_user)
):
    """Create a new financial goal"""
    
    goal = FinancialGoal(
        user_id=str(current_user.id),
        **goal_data.model_dump()
    )
    
    await goal.insert()
    return FinancialGoalResponse(**goal.model_dump())


@router.get("/summary", response_model=FinancialSummary)
async def get_financial_summary(current_user: User = Depends(get_current_user)):
    """Get financial summary/dashboard data"""
    
    # Get financial profile
    profile = await FinancialProfile.find_one({"user_id": str(current_user.id)})
    
    # Get goals
    goals = await FinancialGoal.find({"user_id": str(current_user.id)}).to_list()
    active_goals = len([g for g in goals if g.is_active and not g.is_completed])
    completed_goals = len([g for g in goals if g.is_completed])
    
    # Calculate average goal progress
    if goals:
        total_progress = sum(g.progress_percentage for g in goals if g.is_active)
        avg_progress = total_progress / len([g for g in goals if g.is_active]) if active_goals > 0 else 0
    else:
        avg_progress = 0
    
    if profile:
        monthly_surplus = None
        if profile.monthly_income and profile.total_monthly_expenses:
            monthly_surplus = profile.monthly_income - profile.total_monthly_expenses
        
        return FinancialSummary(
            net_worth=profile.net_worth,
            monthly_income=profile.monthly_income,
            monthly_expenses=profile.total_monthly_expenses,
            monthly_surplus=monthly_surplus,
            savings_rate=profile.savings_rate,
            debt_to_income_ratio=profile.debt_to_income_ratio,
            emergency_fund_months=profile.emergency_fund_months,
            credit_score=profile.credit_score,
            active_goals=active_goals,
            completed_goals=completed_goals,
            total_goal_progress=avg_progress
        )
    else:
        return FinancialSummary(
            net_worth=0,
            active_goals=active_goals,
            completed_goals=completed_goals,
            total_goal_progress=avg_progress
        )
