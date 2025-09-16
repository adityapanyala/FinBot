"""
Financial Knowledge Base
Sample financial documents and knowledge for RAG system
"""

FINANCIAL_KNOWLEDGE_BASE = [
    {
        "title": "Emergency Fund Basics",
        "category": "emergency_planning",
        "source": "financial_education",
        "content": """An emergency fund is a crucial financial safety net that covers unexpected expenses or income loss. 
        Here are the key principles:
        
        1. Target Amount: Save 3-6 months of living expenses. If you have irregular income or work in a volatile industry, consider 6-12 months.
        
        2. Accessibility: Keep your emergency fund in a high-yield savings account or money market account for easy access.
        
        3. Building Strategy: Start with $1,000 as your initial goal, then gradually build to your full target amount.
        
        4. When to Use: Only use for true emergencies like job loss, medical bills, major car repairs, or urgent home repairs.
        
        5. Replenishment: If you use your emergency fund, prioritize rebuilding it as soon as possible."""
    },
    {
        "title": "Investment Diversification Strategies",
        "category": "investing",
        "source": "investment_guide",
        "content": """Diversification is the practice of spreading investments across different asset classes to reduce risk.
        
        Key Diversification Strategies:
        
        1. Asset Class Diversification: Spread investments across stocks, bonds, real estate, and commodities.
        
        2. Geographic Diversification: Include domestic and international investments to reduce country-specific risk.
        
        3. Sector Diversification: Invest across different industries (technology, healthcare, finance, etc.).
        
        4. Time Diversification: Use dollar-cost averaging to invest regularly over time.
        
        5. Risk Level Diversification: Mix conservative, moderate, and growth investments based on your risk tolerance.
        
        Benefits: Reduces portfolio volatility, protects against market downturns, and provides more consistent returns over time."""
    },
    {
        "title": "Budgeting Methods and Techniques",
        "category": "budgeting",
        "source": "personal_finance",
        "content": """Effective budgeting is the foundation of financial health. Here are proven methods:
        
        1. 50/30/20 Rule: Allocate 50% to needs, 30% to wants, and 20% to savings and debt repayment.
        
        2. Zero-Based Budgeting: Assign every dollar a purpose, ensuring income minus expenses equals zero.
        
        3. Envelope Method: Use cash for discretionary categories and stop spending when the envelope is empty.
        
        4. Pay Yourself First: Save and invest before paying other expenses.
        
        5. Automated Budgeting: Set up automatic transfers for savings and bill payments.
        
        Tips for Success:
        - Track expenses for at least one month before creating a budget
        - Review and adjust monthly
        - Build in flexibility for unexpected expenses
        - Use budgeting apps or spreadsheets for easier tracking"""
    },
    {
        "title": "Retirement Planning Fundamentals",
        "category": "retirement",
        "source": "retirement_guide",
        "content": """Planning for retirement requires a long-term strategy and consistent action.
        
        Key Components:
        
        1. Start Early: The power of compound interest makes early contributions extremely valuable.
        
        2. Employer Match: Always contribute enough to get the full employer 401(k) match - it's free money.
        
        3. Retirement Accounts:
        - 401(k): Pre-tax contributions, employer matching
        - Roth IRA: After-tax contributions, tax-free withdrawals in retirement
        - Traditional IRA: Pre-tax contributions, tax-deferred growth
        
        4. Target Contribution: Aim to save 10-15% of your income for retirement.
        
        5. Investment Strategy: Use target-date funds or age-appropriate asset allocation (stocks vs. bonds).
        
        6. Catch-Up Contributions: Workers 50+ can contribute extra to retirement accounts.
        
        Rule of Thumb: You'll need about 70-80% of your pre-retirement income to maintain your lifestyle in retirement."""
    },
    {
        "title": "Credit Score Improvement",
        "category": "credit",
        "source": "credit_education",
        "content": """Your credit score affects loan rates, insurance premiums, and even job opportunities.
        
        Factors Affecting Credit Score:
        1. Payment History (35%): Always pay bills on time
        2. Credit Utilization (30%): Keep balances below 30% of credit limits
        3. Length of Credit History (15%): Keep old accounts open
        4. Types of Credit (10%): Mix of credit cards, loans, etc.
        5. New Credit (10%): Limit hard inquiries
        
        Improvement Strategies:
        - Pay all bills on time, every time
        - Pay down credit card balances
        - Don't close old credit cards
        - Monitor your credit report regularly
        - Dispute any errors immediately
        - Consider becoming an authorized user on someone else's account
        - Keep credit utilization below 10% for excellent scores
        
        Timeline: Positive changes can be seen in 1-3 months, but significant improvements take 6-12 months."""
    },
    {
        "title": "Debt Management and Payoff Strategies",
        "category": "debt_management",
        "source": "debt_guide",
        "content": """Effective debt management is crucial for financial freedom.
        
        Debt Payoff Strategies:
        
        1. Debt Snowball: Pay minimums on all debts, focus extra payments on smallest balance first.
        Pros: Quick wins build motivation
        Cons: May pay more interest overall
        
        2. Debt Avalanche: Pay minimums on all debts, focus extra payments on highest interest rate first.
        Pros: Saves more money in interest
        Cons: May take longer to see progress
        
        3. Debt Consolidation: Combine multiple debts into one payment at a lower interest rate.
        
        4. Balance Transfer: Move high-interest credit card debt to a 0% APR card.
        
        Prevention Tips:
        - Create and stick to a budget
        - Build an emergency fund
        - Avoid lifestyle inflation
        - Use credit cards responsibly
        - Consider the total cost before making large purchases"""
    },
    {
        "title": "Tax Planning Strategies",
        "category": "taxes",
        "source": "tax_guide",
        "content": """Strategic tax planning can save you significant money throughout the year.
        
        Key Strategies:
        
        1. Retirement Contributions: Maximize 401(k) and IRA contributions to reduce taxable income.
        
        2. Tax-Loss Harvesting: Sell losing investments to offset gains and reduce taxes.
        
        3. Health Savings Account (HSA): Triple tax advantage - deductible contributions, tax-free growth, tax-free withdrawals for medical expenses.
        
        4. Flexible Spending Account (FSA): Use pre-tax dollars for medical and dependent care expenses.
        
        5. Charitable Giving: Donate appreciated assets instead of cash for tax benefits.
        
        6. Tax-Efficient Investing: Hold tax-inefficient investments in tax-advantaged accounts.
        
        7. Timing: Consider timing of income and deductions to optimize tax brackets.
        
        Year-End Actions:
        - Maximize retirement contributions
        - Harvest tax losses
        - Make charitable donations
        - Pay deductible expenses"""
    },
    {
        "title": "Risk Tolerance and Investment Allocation",
        "category": "investing",
        "source": "investment_basics",
        "content": """Understanding your risk tolerance is crucial for successful investing.
        
        Risk Tolerance Factors:
        1. Age: Younger investors can typically take more risk
        2. Time Horizon: Longer time frames allow for more aggressive strategies
        3. Financial Situation: Stable income allows for more risk
        4. Personal Comfort: Your emotional ability to handle volatility
        
        Asset Allocation by Risk Level:
        
        Conservative (Low Risk):
        - 70-80% Bonds/Fixed Income
        - 20-30% Stocks
        - Suitable for: Near retirement, low risk tolerance
        
        Moderate (Medium Risk):
        - 40-60% Stocks
        - 40-60% Bonds
        - Suitable for: Balanced approach, medium time horizon
        
        Aggressive (High Risk):
        - 70-90% Stocks
        - 10-30% Bonds
        - Suitable for: Young investors, long time horizon
        
        Rebalancing: Review and adjust your allocation at least annually to maintain your target percentages."""
    }
]


def get_knowledge_by_category(category: str = None):
    """Get financial knowledge filtered by category"""
    if category:
        return [doc for doc in FINANCIAL_KNOWLEDGE_BASE if doc["category"] == category]
    return FINANCIAL_KNOWLEDGE_BASE


def get_categories():
    """Get all available knowledge categories"""
    return list(set(doc["category"] for doc in FINANCIAL_KNOWLEDGE_BASE))
