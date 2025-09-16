import React, { useState, useEffect } from "react";
import { useAuth } from "../contexts/AuthContext";
import { portfolioAPI, handleAPIError } from "../services/api";
import {
  TrendingUp,
  TrendingDown,
  DollarSign,
  Target,
  Plus,
  PieChart,
  BarChart3,
  Calendar,
  Wallet,
  ArrowUpRight,
  ArrowDownRight,
  RefreshCw,
  Shield,
  AlertCircle,
  CheckCircle,
} from "lucide-react";

const DashboardPage = () => {
  const { user } = useAuth();
  const [dashboardData, setDashboardData] = useState(null);
  const [analytics, setAnalytics] = useState(null);
  const [loading, setLoading] = useState(true);
  const [showAddInvestment, setShowAddInvestment] = useState(false);
  const [showAddGoal, setShowAddGoal] = useState(false);

  useEffect(() => {
    loadDashboardData();
  }, []);

  const loadDashboardData = async () => {
    try {
      setLoading(true);
      const [dashboardResponse, analyticsResponse] = await Promise.all([
        portfolioAPI.getDashboard(),
        portfolioAPI.getAnalytics(),
      ]);
      setDashboardData(dashboardResponse.data);
      setAnalytics(analyticsResponse.data);
    } catch (error) {
      console.error("Failed to load dashboard data:", error);
    } finally {
      setLoading(false);
    }
  };

  const formatCurrency = (amount) => {
    return new Intl.NumberFormat("en-IN", {
      style: "currency",
      currency: "INR",
      minimumFractionDigits: 0,
      maximumFractionDigits: 0,
    }).format(amount || 0);
  };

  const formatPercentage = (value) => {
    const num = parseFloat(value) || 0;
    return `${num >= 0 ? "+" : ""}${num.toFixed(2)}%`;
  };

  if (loading) {
    return (
      <div className="min-h-screen bg-gray-50 flex items-center justify-center">
        <div className="flex items-center space-x-2">
          <RefreshCw className="animate-spin h-5 w-5 text-primary-600" />
          <span>Loading your dashboard...</span>
        </div>
      </div>
    );
  }

  const portfolio = dashboardData?.portfolio_summary || {};
  const isPositiveReturn = (portfolio.total_returns_percentage || 0) >= 0;

  return (
    <div className="min-h-screen bg-gray-50">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        {/* Header */}
        <div className="mb-8">
          <h1 className="text-3xl font-bold text-gray-900">
            Welcome back, {user?.full_name || user?.username}! 👋
          </h1>
          <p className="mt-2 text-gray-600">
            Your personalized financial dashboard with real-time analytics
          </p>
        </div>

        {/* Key Metrics */}
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6 mb-8">
          <MetricCard
            title="Total Invested"
            value={formatCurrency(portfolio.total_invested)}
            icon={<Wallet className="h-6 w-6" />}
            color="blue"
          />
          <MetricCard
            title="Current Value"
            value={formatCurrency(portfolio.current_value)}
            icon={<DollarSign className="h-6 w-6" />}
            color="green"
          />
          <MetricCard
            title="Total Returns"
            value={formatCurrency(portfolio.total_gains)}
            subtitle={formatPercentage(portfolio.total_returns_percentage)}
            icon={
              isPositiveReturn ? (
                <TrendingUp className="h-6 w-6" />
              ) : (
                <TrendingDown className="h-6 w-6" />
              )
            }
            color={isPositiveReturn ? "green" : "red"}
          />
          <MetricCard
            title="Active Goals"
            value={
              dashboardData?.goals?.filter((g) => !g.is_achieved).length || 0
            }
            icon={<Target className="h-6 w-6" />}
            color="purple"
          />
        </div>

        {/* Main Content Grid */}
        <div className="grid grid-cols-1 lg:grid-cols-3 gap-8">
          {/* Left Column - Charts and Analytics */}
          <div className="lg:col-span-2 space-y-6">
            {/* Portfolio Performance Chart */}
            <div className="bg-white rounded-lg shadow p-6">
              <div className="flex items-center justify-between mb-4">
                <h3 className="text-lg font-semibold text-gray-900">
                  Portfolio Performance
                </h3>
                <BarChart3 className="h-5 w-5 text-gray-400" />
              </div>
              <PerformanceChart data={dashboardData?.performance_chart || []} />
            </div>

            {/* Asset Allocation */}
            <div className="bg-white rounded-lg shadow p-6">
              <div className="flex items-center justify-between mb-4">
                <h3 className="text-lg font-semibold text-gray-900">
                  Asset Allocation
                </h3>
                <PieChart className="h-5 w-5 text-gray-400" />
              </div>
              <AssetAllocation
                data={dashboardData?.asset_allocation_chart || []}
              />
            </div>

            {/* Recent Investments */}
            <div className="bg-white rounded-lg shadow p-6">
              <div className="flex items-center justify-between mb-4">
                <h3 className="text-lg font-semibold text-gray-900">
                  Recent Investments
                </h3>
                <button
                  onClick={() => setShowAddInvestment(true)}
                  className="flex items-center space-x-1 text-primary-600 hover:text-primary-700"
                >
                  <Plus className="h-4 w-4" />
                  <span>Add Investment</span>
                </button>
              </div>
              <InvestmentsList
                investments={dashboardData?.recent_investments || []}
              />
            </div>
          </div>

          {/* Right Column - Goals and Quick Actions */}
          <div className="space-y-6">
            {/* Quick Actions */}
            <div className="bg-white rounded-lg shadow p-6">
              <h3 className="text-lg font-semibold text-gray-900 mb-4">
                Quick Actions
              </h3>
              <div className="space-y-3">
                <ActionButton
                  onClick={() => setShowAddInvestment(true)}
                  icon={<Plus className="h-4 w-4" />}
                  text="Add Investment"
                  color="primary"
                />
                <ActionButton
                  onClick={() => setShowAddGoal(true)}
                  icon={<Target className="h-4 w-4" />}
                  text="Set Financial Goal"
                  color="secondary"
                />
                <ActionButton
                  onClick={loadDashboardData}
                  icon={<RefreshCw className="h-4 w-4" />}
                  text="Refresh Data"
                  color="gray"
                />
              </div>
            </div>

            {/* Financial Goals */}
            <div className="bg-white rounded-lg shadow p-6">
              <div className="flex items-center justify-between mb-4">
                <h3 className="text-lg font-semibold text-gray-900">
                  Financial Goals
                </h3>
                <button
                  onClick={() => setShowAddGoal(true)}
                  className="flex items-center space-x-1 text-primary-600 hover:text-primary-700"
                >
                  <Plus className="h-4 w-4" />
                  <span>Add Goal</span>
                </button>
              </div>
              <GoalsList goals={dashboardData?.goals || []} />
            </div>

            {/* Top Performers */}
            {analytics?.top_performers && (
              <div className="bg-white rounded-lg shadow p-6">
                <h3 className="text-lg font-semibold text-gray-900 mb-4">
                  Top Performers
                </h3>
                <TopPerformers
                  performers={analytics.top_performers.slice(0, 3)}
                />
              </div>
            )}
          </div>
        </div>

        {/* Modals */}
        {showAddInvestment && (
          <AddInvestmentModal
            onClose={() => setShowAddInvestment(false)}
            onSuccess={() => {
              setShowAddInvestment(false);
              loadDashboardData();
            }}
          />
        )}

        {showAddGoal && (
          <AddGoalModal
            onClose={() => setShowAddGoal(false)}
            onSuccess={() => {
              setShowAddGoal(false);
              loadDashboardData();
            }}
          />
        )}
      </div>
    </div>
  );
};

// Component: Metric Card
const MetricCard = ({ title, value, subtitle, icon, color }) => {
  const colorClasses = {
    blue: "bg-blue-50 text-blue-600",
    green: "bg-green-50 text-green-600",
    red: "bg-red-50 text-red-600",
    purple: "bg-purple-50 text-purple-600",
  };

  return (
    <div className="bg-white rounded-lg shadow p-6">
      <div className="flex items-center">
        <div className={`p-2 rounded-lg ${colorClasses[color]}`}>{icon}</div>
        <div className="ml-4">
          <p className="text-sm font-medium text-gray-600">{title}</p>
          <p className="text-2xl font-bold text-gray-900">{value}</p>
          {subtitle && (
            <p
              className={`text-sm ${
                color === "red" ? "text-red-600" : "text-green-600"
              }`}
            >
              {subtitle}
            </p>
          )}
        </div>
      </div>
    </div>
  );
};

// Component: Action Button
const ActionButton = ({ onClick, icon, text, color }) => {
  const colorClasses = {
    primary: "bg-primary-50 hover:bg-primary-100 text-primary-700",
    secondary: "bg-secondary-50 hover:bg-secondary-100 text-secondary-700",
    gray: "bg-gray-50 hover:bg-gray-100 text-gray-700",
  };

  return (
    <button
      onClick={onClick}
      className={`w-full flex items-center space-x-3 p-3 rounded-lg transition-colors ${colorClasses[color]}`}
    >
      {icon}
      <span className="font-medium">{text}</span>
    </button>
  );
};

// Component: Performance Chart (Simple bars for now)
const PerformanceChart = ({ data }) => {
  if (!data.length) {
    return (
      <div className="text-center text-gray-500 py-8">
        No performance data available. Add investments to see your portfolio
        growth!
      </div>
    );
  }

  return (
    <div className="space-y-2">
      {data.slice(-6).map((item, index) => (
        <div key={index} className="flex items-center space-x-3">
          <span className="text-sm text-gray-600 w-16">{item.month}</span>
          <div className="flex-1 bg-gray-200 rounded-full h-2">
            <div
              className="bg-primary-600 h-2 rounded-full"
              style={{
                width: `${Math.min(
                  (item.value / Math.max(...data.map((d) => d.value))) * 100,
                  100
                )}%`,
              }}
            ></div>
          </div>
          <span className="text-sm font-medium text-gray-900 w-20">
            {new Intl.NumberFormat("en-IN", {
              style: "currency",
              currency: "INR",
              notation: "compact",
            }).format(item.value)}
          </span>
        </div>
      ))}
    </div>
  );
};

// Component: Asset Allocation
const AssetAllocation = ({ data }) => {
  if (!data.length) {
    return (
      <div className="text-center text-gray-500 py-8">
        No allocation data available. Add investments to see your asset
        distribution!
      </div>
    );
  }

  const colors = [
    "bg-blue-500",
    "bg-green-500",
    "bg-yellow-500",
    "bg-purple-500",
  ];

  return (
    <div className="space-y-3">
      {data.map((item, index) => (
        <div key={index} className="flex items-center justify-between">
          <div className="flex items-center space-x-3">
            <div
              className={`w-3 h-3 rounded-full ${
                colors[index % colors.length]
              }`}
            ></div>
            <span className="text-sm text-gray-600">{item.type}</span>
          </div>
          <div className="text-right">
            <span className="text-sm font-medium text-gray-900">
              {item.percentage}%
            </span>
            <p className="text-xs text-gray-500">
              {new Intl.NumberFormat("en-IN", {
                style: "currency",
                currency: "INR",
                notation: "compact",
              }).format(item.value)}
            </p>
          </div>
        </div>
      ))}
    </div>
  );
};

// Component: Investments List
const InvestmentsList = ({ investments }) => {
  if (!investments.length) {
    return (
      <div className="text-center text-gray-500 py-8">
        <div className="mb-4">
          <Wallet className="h-12 w-12 text-gray-300 mx-auto mb-4" />
          <p>No investments yet</p>
          <p className="text-sm">Add your first investment to get started!</p>
        </div>
      </div>
    );
  }

  return (
    <div className="space-y-3">
      {investments.map((investment) => (
        <div
          key={investment.id}
          className="flex items-center justify-between p-3 bg-gray-50 rounded-lg"
        >
          <div>
            <p className="font-medium text-gray-900">{investment.name}</p>
            <p className="text-sm text-gray-600">
              {investment.investment_type.replace("_", " ").toUpperCase()}
            </p>
          </div>
          <div className="text-right">
            <p className="font-medium text-gray-900">
              {new Intl.NumberFormat("en-IN", {
                style: "currency",
                currency: "INR",
                minimumFractionDigits: 0,
              }).format(investment.current_value || investment.invested_amount)}
            </p>
            {investment.returns_percentage && (
              <p
                className={`text-sm ${
                  investment.returns_percentage >= 0
                    ? "text-green-600"
                    : "text-red-600"
                }`}
              >
                {investment.returns_percentage >= 0 ? "+" : ""}
                {investment.returns_percentage.toFixed(2)}%
              </p>
            )}
          </div>
        </div>
      ))}
    </div>
  );
};

// Component: Goals List
const GoalsList = ({ goals }) => {
  if (!goals.length) {
    return (
      <div className="text-center text-gray-500 py-8">
        <div className="mb-4">
          <Target className="h-12 w-12 text-gray-300 mx-auto mb-4" />
          <p>No goals set yet</p>
          <p className="text-sm">Create your first financial goal!</p>
        </div>
      </div>
    );
  }

  return (
    <div className="space-y-4">
      {goals.slice(0, 3).map((goal) => (
        <div key={goal.id} className="p-3 bg-gray-50 rounded-lg">
          <div className="flex items-center justify-between mb-2">
            <p className="font-medium text-gray-900">{goal.title}</p>
            <span className="text-sm text-gray-600">
              {goal.progress_percentage?.toFixed(0) || 0}%
            </span>
          </div>
          <div className="w-full bg-gray-200 rounded-full h-2 mb-2">
            <div
              className="bg-primary-600 h-2 rounded-full"
              style={{
                width: `${Math.min(goal.progress_percentage || 0, 100)}%`,
              }}
            ></div>
          </div>
          <div className="flex justify-between text-sm text-gray-600">
            <span>
              {new Intl.NumberFormat("en-IN", {
                style: "currency",
                currency: "INR",
                notation: "compact",
              }).format(goal.current_amount)}
            </span>
            <span>
              {new Intl.NumberFormat("en-IN", {
                style: "currency",
                currency: "INR",
                notation: "compact",
              }).format(goal.target_amount)}
            </span>
          </div>
        </div>
      ))}
    </div>
  );
};

// Component: Top Performers
const TopPerformers = ({ performers }) => {
  return (
    <div className="space-y-3">
      {performers.map((performer, index) => (
        <div key={index} className="flex items-center justify-between">
          <div className="flex items-center space-x-3">
            <div
              className={`w-6 h-6 rounded-full flex items-center justify-center text-xs font-bold ${
                index === 0
                  ? "bg-yellow-100 text-yellow-800"
                  : index === 1
                  ? "bg-gray-100 text-gray-800"
                  : "bg-orange-100 text-orange-800"
              }`}
            >
              {index + 1}
            </div>
            <span className="text-sm font-medium text-gray-900">
              {performer.name}
            </span>
          </div>
          <div className="text-right">
            <span
              className={`text-sm font-medium ${
                performer.returns >= 0 ? "text-green-600" : "text-red-600"
              }`}
            >
              {performer.returns >= 0 ? "+" : ""}
              {performer.returns}%
            </span>
          </div>
        </div>
      ))}
    </div>
  );
};

// Component: Add Investment Modal (Simplified)
const AddInvestmentModal = ({ onClose, onSuccess }) => {
  const [formData, setFormData] = useState({
    name: "",
    investment_type: "mutual_fund",
    invested_amount: "",
    quantity: "1",
    purchase_price: "",
    purchase_date: new Date().toISOString().split("T")[0],
    platform: "",
  });
  const [loading, setLoading] = useState(false);

  const handleSubmit = async (e) => {
    e.preventDefault();
    setLoading(true);

    try {
      const investmentData = {
        ...formData,
        invested_amount: parseFloat(formData.invested_amount),
        quantity: parseFloat(formData.quantity),
        purchase_price: parseFloat(formData.purchase_price),
        purchase_date: new Date(formData.purchase_date).toISOString(),
      };

      await portfolioAPI.createInvestment(investmentData);
      onSuccess();
    } catch (error) {
      console.error("Failed to create investment:", error);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center p-4 z-50">
      <div className="bg-white rounded-lg max-w-md w-full p-6">
        <h3 className="text-lg font-semibold text-gray-900 mb-4">
          Add Investment
        </h3>
        <form onSubmit={handleSubmit} className="space-y-4">
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-1">
              Investment Name
            </label>
            <input
              type="text"
              required
              value={formData.name}
              onChange={(e) =>
                setFormData({ ...formData, name: e.target.value })
              }
              className="w-full border border-gray-300 rounded-lg px-3 py-2 focus:ring-2 focus:ring-primary-500 focus:border-primary-500"
              placeholder="e.g., HDFC Top 100 Fund"
            />
          </div>

          <div>
            <label className="block text-sm font-medium text-gray-700 mb-1">
              Investment Type
            </label>
            <select
              value={formData.investment_type}
              onChange={(e) =>
                setFormData({ ...formData, investment_type: e.target.value })
              }
              className="w-full border border-gray-300 rounded-lg px-3 py-2 focus:ring-2 focus:ring-primary-500 focus:border-primary-500"
            >
              <option value="mutual_fund">Mutual Fund</option>
              <option value="stock">Stock</option>
              <option value="etf">ETF</option>
              <option value="ppf">PPF</option>
              <option value="elss">ELSS</option>
              <option value="fd">Fixed Deposit</option>
            </select>
          </div>

          <div>
            <label className="block text-sm font-medium text-gray-700 mb-1">
              Invested Amount (₹)
            </label>
            <input
              type="number"
              required
              min="0"
              step="0.01"
              value={formData.invested_amount}
              onChange={(e) =>
                setFormData({ ...formData, invested_amount: e.target.value })
              }
              className="w-full border border-gray-300 rounded-lg px-3 py-2 focus:ring-2 focus:ring-primary-500 focus:border-primary-500"
            />
          </div>

          <div className="flex space-x-4">
            <div className="flex-1">
              <label className="block text-sm font-medium text-gray-700 mb-1">
                Quantity/Units
              </label>
              <input
                type="number"
                required
                min="0"
                step="0.01"
                value={formData.quantity}
                onChange={(e) =>
                  setFormData({ ...formData, quantity: e.target.value })
                }
                className="w-full border border-gray-300 rounded-lg px-3 py-2 focus:ring-2 focus:ring-primary-500 focus:border-primary-500"
              />
            </div>
            <div className="flex-1">
              <label className="block text-sm font-medium text-gray-700 mb-1">
                Purchase Price (₹)
              </label>
              <input
                type="number"
                required
                min="0"
                step="0.01"
                value={formData.purchase_price}
                onChange={(e) =>
                  setFormData({ ...formData, purchase_price: e.target.value })
                }
                className="w-full border border-gray-300 rounded-lg px-3 py-2 focus:ring-2 focus:ring-primary-500 focus:border-primary-500"
              />
            </div>
          </div>

          <div>
            <label className="block text-sm font-medium text-gray-700 mb-1">
              Purchase Date
            </label>
            <input
              type="date"
              required
              value={formData.purchase_date}
              onChange={(e) =>
                setFormData({ ...formData, purchase_date: e.target.value })
              }
              className="w-full border border-gray-300 rounded-lg px-3 py-2 focus:ring-2 focus:ring-primary-500 focus:border-primary-500"
            />
          </div>

          <div>
            <label className="block text-sm font-medium text-gray-700 mb-1">
              Platform (Optional)
            </label>
            <input
              type="text"
              value={formData.platform}
              onChange={(e) =>
                setFormData({ ...formData, platform: e.target.value })
              }
              className="w-full border border-gray-300 rounded-lg px-3 py-2 focus:ring-2 focus:ring-primary-500 focus:border-primary-500"
              placeholder="e.g., Zerodha, Groww"
            />
          </div>

          <div className="flex space-x-3 pt-4">
            <button
              type="button"
              onClick={onClose}
              className="flex-1 px-4 py-2 border border-gray-300 rounded-lg text-gray-700 hover:bg-gray-50"
            >
              Cancel
            </button>
            <button
              type="submit"
              disabled={loading}
              className="flex-1 px-4 py-2 bg-primary-600 text-white rounded-lg hover:bg-primary-700 disabled:opacity-50"
            >
              {loading ? "Adding..." : "Add Investment"}
            </button>
          </div>
        </form>
      </div>
    </div>
  );
};

// Component: Add Goal Modal (Simplified)
const AddGoalModal = ({ onClose, onSuccess }) => {
  const [formData, setFormData] = useState({
    title: "",
    target_amount: "",
    target_date: "",
    category: "general",
    priority: "medium",
    description: "",
  });
  const [loading, setLoading] = useState(false);

  const handleSubmit = async (e) => {
    e.preventDefault();
    setLoading(true);

    try {
      const goalData = {
        ...formData,
        target_amount: parseFloat(formData.target_amount),
        target_date: new Date(formData.target_date).toISOString(),
      };

      await portfolioAPI.createGoal(goalData);
      onSuccess();
    } catch (error) {
      console.error("Failed to create goal:", error);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="fixed inset-0 bg-black bg-opacity-50 flex items-center justify-center p-4 z-50">
      <div className="bg-white rounded-lg max-w-md w-full p-6">
        <h3 className="text-lg font-semibold text-gray-900 mb-4">
          Add Financial Goal
        </h3>
        <form onSubmit={handleSubmit} className="space-y-4">
          <div>
            <label className="block text-sm font-medium text-gray-700 mb-1">
              Goal Title
            </label>
            <input
              type="text"
              required
              value={formData.title}
              onChange={(e) =>
                setFormData({ ...formData, title: e.target.value })
              }
              className="w-full border border-gray-300 rounded-lg px-3 py-2 focus:ring-2 focus:ring-primary-500 focus:border-primary-500"
              placeholder="e.g., Emergency Fund"
            />
          </div>

          <div>
            <label className="block text-sm font-medium text-gray-700 mb-1">
              Target Amount (₹)
            </label>
            <input
              type="number"
              required
              min="0"
              step="0.01"
              value={formData.target_amount}
              onChange={(e) =>
                setFormData({ ...formData, target_amount: e.target.value })
              }
              className="w-full border border-gray-300 rounded-lg px-3 py-2 focus:ring-2 focus:ring-primary-500 focus:border-primary-500"
            />
          </div>

          <div>
            <label className="block text-sm font-medium text-gray-700 mb-1">
              Target Date
            </label>
            <input
              type="date"
              required
              value={formData.target_date}
              onChange={(e) =>
                setFormData({ ...formData, target_date: e.target.value })
              }
              className="w-full border border-gray-300 rounded-lg px-3 py-2 focus:ring-2 focus:ring-primary-500 focus:border-primary-500"
            />
          </div>

          <div>
            <label className="block text-sm font-medium text-gray-700 mb-1">
              Category
            </label>
            <select
              value={formData.category}
              onChange={(e) =>
                setFormData({ ...formData, category: e.target.value })
              }
              className="w-full border border-gray-300 rounded-lg px-3 py-2 focus:ring-2 focus:ring-primary-500 focus:border-primary-500"
            >
              <option value="emergency">Emergency Fund</option>
              <option value="retirement">Retirement</option>
              <option value="house">House Purchase</option>
              <option value="education">Education</option>
              <option value="vacation">Vacation</option>
              <option value="general">General</option>
            </select>
          </div>

          <div>
            <label className="block text-sm font-medium text-gray-700 mb-1">
              Priority
            </label>
            <select
              value={formData.priority}
              onChange={(e) =>
                setFormData({ ...formData, priority: e.target.value })
              }
              className="w-full border border-gray-300 rounded-lg px-3 py-2 focus:ring-2 focus:ring-primary-500 focus:border-primary-500"
            >
              <option value="high">High</option>
              <option value="medium">Medium</option>
              <option value="low">Low</option>
            </select>
          </div>

          <div>
            <label className="block text-sm font-medium text-gray-700 mb-1">
              Description (Optional)
            </label>
            <textarea
              value={formData.description}
              onChange={(e) =>
                setFormData({ ...formData, description: e.target.value })
              }
              className="w-full border border-gray-300 rounded-lg px-3 py-2 focus:ring-2 focus:ring-primary-500 focus:border-primary-500"
              rows="3"
              placeholder="Describe your goal..."
            />
          </div>

          <div className="flex space-x-3 pt-4">
            <button
              type="button"
              onClick={onClose}
              className="flex-1 px-4 py-2 border border-gray-300 rounded-lg text-gray-700 hover:bg-gray-50"
            >
              Cancel
            </button>
            <button
              type="submit"
              disabled={loading}
              className="flex-1 px-4 py-2 bg-primary-600 text-white rounded-lg hover:bg-primary-700 disabled:opacity-50"
            >
              {loading ? "Creating..." : "Create Goal"}
            </button>
          </div>
        </form>
      </div>
    </div>
  );
};

export default DashboardPage;
