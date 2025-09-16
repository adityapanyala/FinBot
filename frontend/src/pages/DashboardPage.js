import React, { useState, useEffect } from 'react';
import { useAuth } from '../hooks/useAuth';
import { financialAPI, formatCurrency, formatPercentage, handleAPIError } from '../services/api';

const DashboardPage = () => {
  const { user, isAuthenticated } = useAuth();
  const [financialSummary, setFinancialSummary] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    if (isAuthenticated) {
      loadDashboardData();
    }
  }, [isAuthenticated]);

  const loadDashboardData = async () => {
    try {
      setLoading(true);
      const response = await financialAPI.getSummary();
      setFinancialSummary(response.data);
    } catch (error) {
      const errorInfo = handleAPIError(error);
      setError(errorInfo.message);
    } finally {
      setLoading(false);
    }
  };

  const getLifeStageInfo = (age) => {
    if (!age) return { stage: 'Getting Started', description: 'Set up your profile to get personalized advice' };
    
    if (age < 30) return { 
      stage: 'Early Career', 
      description: 'Focus on emergency fund, SIPs, and basic insurance',
      icon: '🚀'
    };
    if (age < 40) return { 
      stage: 'Career Building', 
      description: 'Optimize investments, consider home purchase, tax planning',
      icon: '📈'
    };
    if (age < 50) return { 
      stage: 'Wealth Accumulation', 
      description: 'Maximize earnings, diversify portfolio, family planning',
      icon: '💰'
    };
    if (age < 60) return { 
      stage: 'Pre-Retirement', 
      description: 'Reduce risk, plan withdrawal strategy, healthcare focus',
      icon: '🎯'
    };
    return { 
      stage: 'Retirement', 
      description: 'Capital preservation, regular income, legacy planning',
      icon: '🏡'
    };
  };

  const getHealthScore = (summary) => {
    if (!summary) return 0;
    
    let score = 0;
    let factors = 0;
    
    // Emergency fund (30% weight)
    if (summary.emergency_fund_months) {
      factors++;
      if (summary.emergency_fund_months >= 6) score += 30;
      else if (summary.emergency_fund_months >= 3) score += 20;
      else score += 10;
    }
    
    // Savings rate (25% weight)
    if (summary.savings_rate) {
      factors++;
      if (summary.savings_rate >= 20) score += 25;
      else if (summary.savings_rate >= 10) score += 20;
      else score += 10;
    }
    
    // Debt management (25% weight)
    if (summary.debt_to_income_ratio !== null) {
      factors++;
      if (summary.debt_to_income_ratio <= 20) score += 25;
      else if (summary.debt_to_income_ratio <= 40) score += 15;
      else score += 5;
    }
    
    // Goals progress (20% weight)
    if (summary.active_goals > 0) {
      factors++;
      if (summary.total_goal_progress >= 75) score += 20;
      else if (summary.total_goal_progress >= 50) score += 15;
      else score += 10;
    }
    
    return factors > 0 ? Math.round(score / factors * (100/100)) : 0;
  };

  const lifeStageInfo = getLifeStageInfo(user?.age);
  const healthScore = getHealthScore(financialSummary);

  if (!isAuthenticated) {
    return (
      <div className="min-h-screen flex items-center justify-center bg-gray-50">
        <div className="text-center p-8">
          <h2 className="text-2xl font-bold text-gray-900 mb-4">Please Sign In</h2>
          <p className="text-gray-600 mb-6">You need to sign in to access your dashboard.</p>
          <a href="/auth" className="btn-primary">Sign In</a>
        </div>
      </div>
    );
  }

  if (loading) {
    return (
      <div className="min-h-screen bg-gray-50 flex items-center justify-center">
        <div className="text-center">
          <div className="animate-spin rounded-full h-12 w-12 border-b-2 border-primary-600 mx-auto mb-4"></div>
          <p className="text-gray-600">Loading your financial dashboard...</p>
        </div>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-gray-50 py-6">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        {/* Header */}
        <div className="mb-8">
          <h1 className="font-display font-bold text-3xl text-gray-900 mb-2">
            Welcome back, {user?.full_name?.split(' ')[0] || 'Friend'}! 👋
          </h1>
          <p className="text-gray-600">
            Here's your personalized financial overview for India
          </p>
        </div>

        {error && (
          <div className="mb-6 p-4 bg-red-50 border border-red-200 rounded-lg text-red-700">
            {error}
          </div>
        )}

        <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
          {/* Left Column - Main Stats */}
          <div className="lg:col-span-2 space-y-6">
            {/* Financial Health Score */}
            <div className="card p-6">
              <div className="flex items-center justify-between mb-4">
                <h2 className="font-display font-semibold text-xl text-gray-900">
                  Financial Health Score
                </h2>
                <span className="text-2xl">{healthScore >= 80 ? '🔥' : healthScore >= 60 ? '👍' : '📈'}</span>
              </div>
              
              <div className="flex items-center space-x-4">
                <div className="flex-1">
                  <div className="w-full bg-gray-200 rounded-full h-3">
                    <div 
                      className={`h-3 rounded-full transition-all duration-1000 ${
                        healthScore >= 80 ? 'bg-green-500' : 
                        healthScore >= 60 ? 'bg-yellow-500' : 'bg-red-500'
                      }`}
                      style={{ width: `${healthScore}%` }}
                    ></div>
                  </div>
                </div>
                <div className="text-2xl font-bold text-gray-900">
                  {healthScore}/100
                </div>
              </div>
              
              <p className="text-sm text-gray-600 mt-3">
                {healthScore >= 80 ? 'Excellent! Your finances are on track.' :
                 healthScore >= 60 ? 'Good progress! A few improvements will boost your score.' :
                 'Getting started! Focus on building your financial foundation.'}
              </p>
            </div>

            {/* Quick Stats Grid */}
            <div className="grid grid-cols-2 lg:grid-cols-4 gap-4">
              <div className="card p-4 text-center">
                <div className="text-2xl font-bold text-primary-600">
                  {formatCurrency(financialSummary?.net_worth || 0)}
                </div>
                <div className="text-sm text-gray-600">Net Worth</div>
              </div>
              
              <div className="card p-4 text-center">
                <div className="text-2xl font-bold text-secondary-600">
                  {formatPercentage(financialSummary?.savings_rate || 0)}
                </div>
                <div className="text-sm text-gray-600">Savings Rate</div>
              </div>
              
              <div className="card p-4 text-center">
                <div className="text-2xl font-bold text-accent-600">
                  {financialSummary?.active_goals || 0}
                </div>
                <div className="text-sm text-gray-600">Active Goals</div>
              </div>
              
              <div className="card p-4 text-center">
                <div className="text-2xl font-bold text-orange-600">
                  {financialSummary?.emergency_fund_months || 0}
                </div>
                <div className="text-sm text-gray-600">Emergency Months</div>
              </div>
            </div>

            {/* Monthly Overview */}
            {financialSummary?.monthly_income && (
              <div className="card p-6">
                <h3 className="font-display font-semibold text-lg text-gray-900 mb-4">
                  Monthly Cash Flow 💰
                </h3>
                
                <div className="space-y-4">
                  <div className="flex justify-between items-center">
                    <span className="text-gray-600">Income</span>
                    <span className="font-semibold text-green-600">
                      + {formatCurrency(financialSummary.monthly_income)}
                    </span>
                  </div>
                  
                  <div className="flex justify-between items-center">
                    <span className="text-gray-600">Expenses</span>
                    <span className="font-semibold text-red-600">
                      - {formatCurrency(financialSummary.monthly_expenses || 0)}
                    </span>
                  </div>
                  
                  <div className="border-t pt-4">
                    <div className="flex justify-between items-center">
                      <span className="font-semibold text-gray-900">Surplus</span>
                      <span className={`font-bold text-lg ${
                        (financialSummary.monthly_surplus || 0) > 0 ? 'text-green-600' : 'text-red-600'
                      }`}>
                        {formatCurrency(financialSummary.monthly_surplus || 0)}
                      </span>
                    </div>
                  </div>
                </div>
              </div>
            )}

            {/* Indian Tax Context */}
            <div className="card p-6 bg-gradient-to-r from-orange-50 to-green-50 border-orange-200">
              <div className="flex items-center space-x-2 mb-4">
                <span className="text-2xl">🇮🇳</span>
                <h3 className="font-display font-semibold text-lg text-gray-900">
                  Indian Tax Planning
                </h3>
              </div>
              
              <div className="space-y-3">
                <div className="flex justify-between items-center">
                  <span className="text-gray-700">Section 80C Limit</span>
                  <span className="font-semibold text-primary-600">₹1.5 Lakh</span>
                </div>
                
                <div className="flex justify-between items-center">
                  <span className="text-gray-700">Health Insurance (80D)</span>
                  <span className="font-semibold text-secondary-600">₹25,000</span>
                </div>
                
                <div className="bg-white p-3 rounded-lg border border-orange-200">
                  <p className="text-sm text-gray-700">
                    💡 <strong>Tip:</strong> Optimize your investments with ELSS, PPF, and health insurance 
                    to maximize tax savings for FY 2024-25.
                  </p>
                </div>
              </div>
            </div>
          </div>

          {/* Right Column - Profile & Actions */}
          <div className="space-y-6">
            {/* Life Stage Card */}
            <div className="card p-6">
              <div className="text-center mb-4">
                <div className="text-4xl mb-2">{lifeStageInfo.icon}</div>
                <h3 className="font-display font-semibold text-lg text-gray-900">
                  {lifeStageInfo.stage}
                </h3>
                <p className="text-sm text-gray-600 mt-2">
                  {lifeStageInfo.description}
                </p>
              </div>
            </div>

            {/* Quick Actions */}
            <div className="card p-6">
              <h3 className="font-display font-semibold text-lg text-gray-900 mb-4">
                Quick Actions
              </h3>
              
              <div className="space-y-3">
                <a 
                  href="/chat" 
                  className="block w-full btn-primary text-center py-3"
                >
                  💬 Chat with FinBot
                </a>
                
                <button className="w-full btn-outline py-3">
                  📊 Update Financial Profile
                </button>
                
                <button className="w-full btn-outline py-3">
                  🎯 Set New Goals
                </button>
                
                <button className="w-full btn-outline py-3">
                  📈 Investment Recommendations
                </button>
              </div>
            </div>

            {/* Indian Investment Highlights */}
            <div className="card p-6">
              <h3 className="font-display font-semibold text-lg text-gray-900 mb-4">
                Popular in India 🔥
              </h3>
              
              <div className="space-y-3 text-sm">
                <div className="flex justify-between items-center">
                  <span className="text-gray-700">PPF Returns</span>
                  <span className="font-semibold text-green-600">7.1%</span>
                </div>
                
                <div className="flex justify-between items-center">
                  <span className="text-gray-700">ELSS 3Y Returns</span>
                  <span className="font-semibold text-blue-600">12-15%</span>
                </div>
                
                <div className="flex justify-between items-center">
                  <span className="text-gray-700">NPS Tax Benefit</span>
                  <span className="font-semibold text-purple-600">₹2L</span>
                </div>
                
                <div className="bg-gray-50 p-3 rounded-lg mt-4">
                  <p className="text-xs text-gray-600">
                    💡 Returns are historical and not guaranteed. Consult a SEBI-registered advisor for personalized advice.
                  </p>
                </div>
              </div>
            </div>

            {/* Goals Progress */}
            {financialSummary?.active_goals > 0 && (
              <div className="card p-6">
                <h3 className="font-display font-semibold text-lg text-gray-900 mb-4">
                  Goals Progress 🎯
                </h3>
                
                <div className="space-y-3">
                  <div>
                    <div className="flex justify-between text-sm mb-1">
                      <span className="text-gray-600">Overall Progress</span>
                      <span className="font-medium">{formatPercentage(financialSummary.total_goal_progress || 0)}</span>
                    </div>
                    <div className="w-full bg-gray-200 rounded-full h-2">
                      <div 
                        className="bg-primary-500 h-2 rounded-full transition-all duration-1000"
                        style={{ width: `${financialSummary.total_goal_progress || 0}%` }}
                      ></div>
                    </div>
                  </div>
                  
                  <div className="text-center pt-2">
                    <p className="text-sm text-gray-600">
                      {financialSummary.active_goals} active goals • {financialSummary.completed_goals || 0} completed
                    </p>
                  </div>
                </div>
              </div>
            )}
          </div>
        </div>
      </div>
    </div>
  );
};

export default DashboardPage;
