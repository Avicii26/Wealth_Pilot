<<<<<<< HEAD
<<<<<<< HEAD
import pandas as pd
import random
import uuid
import json
from datetime import datetime, timedelta
from faker import Faker

fake = Faker()

# Output file path
OUTPUT_FILE = "data/clients.csv"

# NASDAQ and NYSE Stock Tickers - Categorized by Risk and Sector
NASDAQ_TECH_GROWTH = ["AAPL", "MSFT", "GOOGL", "META", "NVDA", "AMD", "TSLA", "NFLX", "AMZN", "ADBE"]
NASDAQ_BIOTECH = ["MRNA", "GILD", "REGN", "VRTX", "BIIB"]
NYSE_BLUE_CHIP = ["JPM", "BAC", "WMT", "JNJ", "PG", "KO", "PFE", "XOM", "CVX"]
NYSE_DIVIDEND = ["T", "VZ", "MO", "SO", "DUK"]
ETF_DIVERSIFIED = ["SPY", "QQQ", "IWM", "VTI", "VOO"]
ETF_SECTOR = ["XLF", "XLE", "XLK", "XLV", "XLY"]
ETF_BONDS = ["BND", "AGG", "TLT", "LQD"]
COMMODITIES = ["GLD", "SLV", "USO"]

# Investment Categories
INVESTMENT_CATEGORIES = {
    "Aggressive Growth": {
        "stocks": NASDAQ_TECH_GROWTH + NASDAQ_BIOTECH,
        "etfs": ["QQQ", "XLK"],
        "allocation": {"stocks": 0.75, "etfs": 0.20, "bonds": 0.05}
    },
    "Growth": {
        "stocks": NASDAQ_TECH_GROWTH + NYSE_BLUE_CHIP[:5],
        "etfs": ["SPY", "QQQ", "VTI"],
        "allocation": {"stocks": 0.60, "etfs": 0.30, "bonds": 0.10}
    },
    "Moderate": {
        "stocks": NYSE_BLUE_CHIP + NASDAQ_TECH_GROWTH[:5],
        "etfs": ETF_DIVERSIFIED + ETF_SECTOR[:2],
        "allocation": {"stocks": 0.45, "etfs": 0.35, "bonds": 0.20}
    },
    "Conservative": {
        "stocks": NYSE_BLUE_CHIP + NYSE_DIVIDEND,
        "etfs": ETF_DIVERSIFIED + ETF_BONDS,
        "allocation": {"stocks": 0.30, "etfs": 0.30, "bonds": 0.40}
    },
    "Income-Focused": {
        "stocks": NYSE_DIVIDEND + NYSE_BLUE_CHIP[:5],
        "etfs": ETF_BONDS + ["VYM", "SCHD"],
        "allocation": {"stocks": 0.25, "etfs": 0.25, "bonds": 0.50}
    }
}

# Occupation categories with typical salary ranges
OCCUPATIONS = {
    "Technology": {"titles": ["Software Engineer", "Data Scientist", "Product Manager", "CTO", "Tech Entrepreneur"], 
                   "salary_range": (80000, 350000)},
    "Finance": {"titles": ["Investment Banker", "Financial Analyst", "CFO", "Portfolio Manager", "Hedge Fund Manager"], 
                "salary_range": (90000, 500000)},
    "Healthcare": {"titles": ["Physician", "Surgeon", "Dentist", "Medical Director", "Healthcare Executive"], 
                   "salary_range": (150000, 450000)},
    "Legal": {"titles": ["Attorney", "Partner", "Corporate Counsel", "Judge"], 
              "salary_range": (100000, 400000)},
    "Business": {"titles": ["CEO", "VP Sales", "Marketing Director", "Consultant", "Business Owner"], 
                 "salary_range": (85000, 600000)},
    "Real Estate": {"titles": ["Real Estate Developer", "Property Manager", "Realtor", "Real Estate Investor"], 
                    "salary_range": (70000, 350000)},
    "Education": {"titles": ["Professor", "Dean", "School Administrator", "Education Consultant"], 
                  "salary_range": (60000, 180000)},
    "Retired": {"titles": ["Retired Executive", "Retired Professional", "Retired Entrepreneur"], 
                "salary_range": (0, 0)}
}

def generate_portfolio(risk_profile, total_balance, age):
    """Generate realistic portfolio based on risk profile and balance"""
    portfolio = {}
    category = INVESTMENT_CATEGORIES.get(risk_profile, INVESTMENT_CATEGORIES["Moderate"])
    
    # Adjust allocation based on age (older = more conservative)
    if age > 60:
        allocation = {"stocks": max(0.2, category["allocation"]["stocks"] - 0.15),
                     "etfs": category["allocation"]["etfs"] + 0.05,
                     "bonds": min(0.6, category["allocation"]["bonds"] + 0.10)}
    elif age < 35:
        allocation = {"stocks": min(0.85, category["allocation"]["stocks"] + 0.10),
                     "etfs": category["allocation"]["etfs"],
                     "bonds": max(0.05, category["allocation"]["bonds"] - 0.10)}
    else:
        allocation = category["allocation"]
    
    # Select stocks
    num_stocks = random.randint(4, 8)
    selected_stocks = random.sample(category["stocks"], min(num_stocks, len(category["stocks"])))
    
    # Select ETFs
    num_etfs = random.randint(2, 4)
    selected_etfs = random.sample(category["etfs"], min(num_etfs, len(category["etfs"])))
    
    # Allocate amounts
    stock_amount = total_balance * allocation["stocks"]
    etf_amount = total_balance * allocation["etfs"]
    
    # Distribute among stocks
    for stock in selected_stocks:
        weight = random.uniform(0.05, 0.25)
        portfolio[stock] = round(stock_amount * weight, 2)
    
    # Distribute among ETFs
    for etf in selected_etfs:
        weight = random.uniform(0.15, 0.35)
        portfolio[etf] = round(etf_amount * weight, 2)
    
    # Add bonds for conservative portfolios
    if allocation["bonds"] > 0.15:
        bond_etf = random.choice(ETF_BONDS)
        portfolio[bond_etf] = round(total_balance * allocation["bonds"], 2)
    
    return json.dumps(portfolio)

def generate_investment_goals(age, risk_profile, occupation_sector):
    """Generate realistic financial goals based on client profile"""
    if age < 35:
        goals = ["Wealth Accumulation", "Home Purchase", "Aggressive Growth", "Tech Portfolio Growth"]
    elif age < 50:
        goals = ["Retirement Planning", "Children's Education", "Wealth Growth", "Estate Planning"]
    elif age < 65:
        goals = ["Pre-Retirement Planning", "Income Generation", "Capital Preservation", "Legacy Planning"]
    else:
        goals = ["Capital Preservation", "Income Generation", "Estate Planning", "Charitable Giving"]
    
    if occupation_sector == "Retired":
        return "Income Generation"
    
    return random.choice(goals)

def generate_realistic_client():
    """Generate a single realistic client with detailed information"""
    
    # Basic demographics
    age = random.randint(25, 75)
    gender = random.choice(["Male", "Female"])
    first_name = fake.first_name_male() if gender == "Male" else fake.first_name_female()
    last_name = fake.last_name()
    
    # Occupation and income
    if age >= 65 and random.random() > 0.3:
        occupation_sector = "Retired"
    else:
        occupation_sector = random.choice(list(OCCUPATIONS.keys()))
    
    occupation_data = OCCUPATIONS[occupation_sector]
    job_title = random.choice(occupation_data["titles"])
    
    if occupation_sector == "Retired":
        annual_income = random.randint(40000, 120000)  # Pension/Social Security
        years_employed = 0
    else:
        salary_min, salary_max = occupation_data["salary_range"]
        annual_income = random.randint(salary_min, salary_max)
        years_employed = min(age - 22, random.randint(2, 30))
    
    # Financial metrics
    credit_score = random.randint(650, 850)
    
    # Portfolio value based on age and income
    if age < 35:
        balance_multiplier = random.uniform(0.5, 2.5)
    elif age < 50:
        balance_multiplier = random.uniform(2, 6)
    elif age < 65:
        balance_multiplier = random.uniform(4, 10)
    else:
        balance_multiplier = random.uniform(5, 15)
    
    total_balance = round(annual_income * balance_multiplier, 2)
    total_balance = max(50000, min(total_balance, 10000000))  # Cap between 50K and 10M
    
    # Risk profile based on age and occupation
    if age < 35:
        risk_profiles = ["Aggressive Growth", "Growth"]
        weights = [0.6, 0.4]
    elif age < 50:
        risk_profiles = ["Growth", "Moderate", "Aggressive Growth"]
        weights = [0.5, 0.3, 0.2]
    elif age < 65:
        risk_profiles = ["Moderate", "Growth", "Conservative"]
        weights = [0.5, 0.3, 0.2]
    else:
        risk_profiles = ["Conservative", "Moderate", "Income-Focused"]
        weights = [0.5, 0.3, 0.2]
    
    risk_profile = random.choices(risk_profiles, weights=weights)[0]
    
    # Investment experience
    investment_experience = min(years_employed, random.randint(1, 25))
    
    # Financial goals
    financial_goal = generate_investment_goals(age, risk_profile, occupation_sector)
    
    # Contact and location
    city = fake.city()
    state = fake.state()
    location = f"{city}, {state}"
    email = f"{first_name.lower()}.{last_name.lower()}@{fake.free_email_domain()}"
    phone = fake.phone_number()
    
    # Account details
    account_opened = fake.date_between(start_date='-15y', end_date='today')
    tenure_years = (datetime.now() - datetime.strptime(str(account_opened), '%Y-%m-%d')).days // 365
    
    # Investment products
    num_products = random.randint(2, 6)
    has_credit_card = 1 if random.random() > 0.3 else 0
    is_active = 1 if random.random() > 0.15 else 0
    
    # Tax bracket (estimated)
    if annual_income < 50000:
        tax_bracket = "12%"
    elif annual_income < 100000:
        tax_bracket = "22%"
    elif annual_income < 200000:
        tax_bracket = "24%"
    elif annual_income < 350000:
        tax_bracket = "32%"
    else:
        tax_bracket = "35%"
    
    # Liquidity needs
    liquidity_needs = random.choice(["Low", "Medium", "High"])
    
    # Time horizon
    if age < 40:
        time_horizon = "Long-term (20+ years)"
    elif age < 55:
        time_horizon = "Medium-term (10-20 years)"
    elif age < 65:
        time_horizon = "Short-term (5-10 years)"
    else:
        time_horizon = "Short-term (0-5 years)"
    
    # Generate portfolio
    portfolio = generate_portfolio(risk_profile, total_balance, age)
    
    # Marital status and dependents
    marital_status = random.choice(["Single", "Married", "Divorced", "Widowed"])
    if age < 30:
        dependents = random.randint(0, 1)
    elif age < 50:
        dependents = random.randint(0, 3)
    else:
        dependents = random.randint(0, 1)
    
    client = {
        "ClientId": str(uuid.uuid4())[:8],
        "FirstName": first_name,
        "LastName": last_name,
        "Email": email,
        "Phone": phone,
        "Age": age,
        "Gender": gender,
        "MaritalStatus": marital_status,
        "Dependents": dependents,
        "Location": location,
        "Occupation": job_title,
        "OccupationSector": occupation_sector,
        "YearsEmployed": years_employed,
        "AnnualIncome": annual_income,
        "TaxBracket": tax_bracket,
        "CreditScore": credit_score,
        "NetWorth": total_balance,
        "LiquidAssets": round(total_balance * random.uniform(0.6, 0.9), 2),
        "RiskProfile": risk_profile,
        "InvestmentExperience": f"{investment_experience} years",
        "FinancialGoal": financial_goal,
        "TimeHorizon": time_horizon,
        "LiquidityNeeds": liquidity_needs,
        "AccountOpenDate": str(account_opened),
        "TenureYears": tenure_years,
        "NumOfProducts": num_products,
        "HasCreditCard": has_credit_card,
        "IsActiveMember": is_active,
        "LastContactDate": str(fake.date_between(start_date='-90d', end_date='today')),
        "PreferredContactMethod": random.choice(["Email", "Phone", "Video Call", "In-Person"]),
        "Portfolio": portfolio,
        "Notes": f"Client since {account_opened.year}. {random.choice(['Highly engaged investor', 'Prefers quarterly reviews', 'Tech-savvy client', 'Values personal service', 'Long-term focused'])}"
    }
    
    return client

def generate_enhanced_clients(num_clients=50):
    """Generate multiple realistic clients"""
    clients = []
    
    print(f"Generating {num_clients} realistic clients with NASDAQ/NYSE portfolios...")
    
    for i in range(num_clients):
        client = generate_realistic_client()
        clients.append(client)
        if (i + 1) % 10 == 0:
            print(f"Generated {i + 1}/{num_clients} clients...")
    
    df = pd.DataFrame(clients)
    df.to_csv(OUTPUT_FILE, index=False)
    print(f"\nSuccessfully generated {num_clients} clients to {OUTPUT_FILE}")
    print(f"\nSample client data:")
    print(df[['FirstName', 'LastName', 'Age', 'Occupation', 'NetWorth', 'RiskProfile']].head())
    print(f"\nRisk Profile Distribution:")
    print(df['RiskProfile'].value_counts())
    print(f"\nOccupation Sector Distribution:")
    print(df['OccupationSector'].value_counts())

if __name__ == "__main__":
    generate_enhanced_clients(50)
=======
import pandas as pd
import random
import uuid
import json
from datetime import datetime, timedelta
from faker import Faker

fake = Faker()

# Output file path
OUTPUT_FILE = "data/clients.csv"

# NASDAQ and NYSE Stock Tickers - Categorized by Risk and Sector
NASDAQ_TECH_GROWTH = ["AAPL", "MSFT", "GOOGL", "META", "NVDA", "AMD", "TSLA", "NFLX", "AMZN", "ADBE"]
NASDAQ_BIOTECH = ["MRNA", "GILD", "REGN", "VRTX", "BIIB"]
NYSE_BLUE_CHIP = ["JPM", "BAC", "WMT", "JNJ", "PG", "KO", "PFE", "XOM", "CVX"]
NYSE_DIVIDEND = ["T", "VZ", "MO", "SO", "DUK"]
ETF_DIVERSIFIED = ["SPY", "QQQ", "IWM", "VTI", "VOO"]
ETF_SECTOR = ["XLF", "XLE", "XLK", "XLV", "XLY"]
ETF_BONDS = ["BND", "AGG", "TLT", "LQD"]
COMMODITIES = ["GLD", "SLV", "USO"]

# Investment Categories
INVESTMENT_CATEGORIES = {
    "Aggressive Growth": {
        "stocks": NASDAQ_TECH_GROWTH + NASDAQ_BIOTECH,
        "etfs": ["QQQ", "XLK"],
        "allocation": {"stocks": 0.75, "etfs": 0.20, "bonds": 0.05}
    },
    "Growth": {
        "stocks": NASDAQ_TECH_GROWTH + NYSE_BLUE_CHIP[:5],
        "etfs": ["SPY", "QQQ", "VTI"],
        "allocation": {"stocks": 0.60, "etfs": 0.30, "bonds": 0.10}
    },
    "Moderate": {
        "stocks": NYSE_BLUE_CHIP + NASDAQ_TECH_GROWTH[:5],
        "etfs": ETF_DIVERSIFIED + ETF_SECTOR[:2],
        "allocation": {"stocks": 0.45, "etfs": 0.35, "bonds": 0.20}
    },
    "Conservative": {
        "stocks": NYSE_BLUE_CHIP + NYSE_DIVIDEND,
        "etfs": ETF_DIVERSIFIED + ETF_BONDS,
        "allocation": {"stocks": 0.30, "etfs": 0.30, "bonds": 0.40}
    },
    "Income-Focused": {
        "stocks": NYSE_DIVIDEND + NYSE_BLUE_CHIP[:5],
        "etfs": ETF_BONDS + ["VYM", "SCHD"],
        "allocation": {"stocks": 0.25, "etfs": 0.25, "bonds": 0.50}
    }
}

# Occupation categories with typical salary ranges
OCCUPATIONS = {
    "Technology": {"titles": ["Software Engineer", "Data Scientist", "Product Manager", "CTO", "Tech Entrepreneur"], 
                   "salary_range": (80000, 350000)},
    "Finance": {"titles": ["Investment Banker", "Financial Analyst", "CFO", "Portfolio Manager", "Hedge Fund Manager"], 
                "salary_range": (90000, 500000)},
    "Healthcare": {"titles": ["Physician", "Surgeon", "Dentist", "Medical Director", "Healthcare Executive"], 
                   "salary_range": (150000, 450000)},
    "Legal": {"titles": ["Attorney", "Partner", "Corporate Counsel", "Judge"], 
              "salary_range": (100000, 400000)},
    "Business": {"titles": ["CEO", "VP Sales", "Marketing Director", "Consultant", "Business Owner"], 
                 "salary_range": (85000, 600000)},
    "Real Estate": {"titles": ["Real Estate Developer", "Property Manager", "Realtor", "Real Estate Investor"], 
                    "salary_range": (70000, 350000)},
    "Education": {"titles": ["Professor", "Dean", "School Administrator", "Education Consultant"], 
                  "salary_range": (60000, 180000)},
    "Retired": {"titles": ["Retired Executive", "Retired Professional", "Retired Entrepreneur"], 
                "salary_range": (0, 0)}
}

def generate_portfolio(risk_profile, total_balance, age):
    """Generate realistic portfolio based on risk profile and balance"""
    portfolio = {}
    category = INVESTMENT_CATEGORIES.get(risk_profile, INVESTMENT_CATEGORIES["Moderate"])
    
    # Adjust allocation based on age (older = more conservative)
    if age > 60:
        allocation = {"stocks": max(0.2, category["allocation"]["stocks"] - 0.15),
                     "etfs": category["allocation"]["etfs"] + 0.05,
                     "bonds": min(0.6, category["allocation"]["bonds"] + 0.10)}
    elif age < 35:
        allocation = {"stocks": min(0.85, category["allocation"]["stocks"] + 0.10),
                     "etfs": category["allocation"]["etfs"],
                     "bonds": max(0.05, category["allocation"]["bonds"] - 0.10)}
    else:
        allocation = category["allocation"]
    
    # Select stocks
    num_stocks = random.randint(4, 8)
    selected_stocks = random.sample(category["stocks"], min(num_stocks, len(category["stocks"])))
    
    # Select ETFs
    num_etfs = random.randint(2, 4)
    selected_etfs = random.sample(category["etfs"], min(num_etfs, len(category["etfs"])))
    
    # Allocate amounts
    stock_amount = total_balance * allocation["stocks"]
    etf_amount = total_balance * allocation["etfs"]
    
    # Distribute among stocks
    for stock in selected_stocks:
        weight = random.uniform(0.05, 0.25)
        portfolio[stock] = round(stock_amount * weight, 2)
    
    # Distribute among ETFs
    for etf in selected_etfs:
        weight = random.uniform(0.15, 0.35)
        portfolio[etf] = round(etf_amount * weight, 2)
    
    # Add bonds for conservative portfolios
    if allocation["bonds"] > 0.15:
        bond_etf = random.choice(ETF_BONDS)
        portfolio[bond_etf] = round(total_balance * allocation["bonds"], 2)
    
    return json.dumps(portfolio)

def generate_investment_goals(age, risk_profile, occupation_sector):
    """Generate realistic financial goals based on client profile"""
    if age < 35:
        goals = ["Wealth Accumulation", "Home Purchase", "Aggressive Growth", "Tech Portfolio Growth"]
    elif age < 50:
        goals = ["Retirement Planning", "Children's Education", "Wealth Growth", "Estate Planning"]
    elif age < 65:
        goals = ["Pre-Retirement Planning", "Income Generation", "Capital Preservation", "Legacy Planning"]
    else:
        goals = ["Capital Preservation", "Income Generation", "Estate Planning", "Charitable Giving"]
    
    if occupation_sector == "Retired":
        return "Income Generation"
    
    return random.choice(goals)

def generate_realistic_client():
    """Generate a single realistic client with detailed information"""
    
    # Basic demographics
    age = random.randint(25, 75)
    gender = random.choice(["Male", "Female"])
    first_name = fake.first_name_male() if gender == "Male" else fake.first_name_female()
    last_name = fake.last_name()
    
    # Occupation and income
    if age >= 65 and random.random() > 0.3:
        occupation_sector = "Retired"
    else:
        occupation_sector = random.choice(list(OCCUPATIONS.keys()))
    
    occupation_data = OCCUPATIONS[occupation_sector]
    job_title = random.choice(occupation_data["titles"])
    
    if occupation_sector == "Retired":
        annual_income = random.randint(40000, 120000)  # Pension/Social Security
        years_employed = 0
    else:
        salary_min, salary_max = occupation_data["salary_range"]
        annual_income = random.randint(salary_min, salary_max)
        years_employed = min(age - 22, random.randint(2, 30))
    
    # Financial metrics
    credit_score = random.randint(650, 850)
    
    # Portfolio value based on age and income
    if age < 35:
        balance_multiplier = random.uniform(0.5, 2.5)
    elif age < 50:
        balance_multiplier = random.uniform(2, 6)
    elif age < 65:
        balance_multiplier = random.uniform(4, 10)
    else:
        balance_multiplier = random.uniform(5, 15)
    
    total_balance = round(annual_income * balance_multiplier, 2)
    total_balance = max(50000, min(total_balance, 10000000))  # Cap between 50K and 10M
    
    # Risk profile based on age and occupation
    if age < 35:
        risk_profiles = ["Aggressive Growth", "Growth"]
        weights = [0.6, 0.4]
    elif age < 50:
        risk_profiles = ["Growth", "Moderate", "Aggressive Growth"]
        weights = [0.5, 0.3, 0.2]
    elif age < 65:
        risk_profiles = ["Moderate", "Growth", "Conservative"]
        weights = [0.5, 0.3, 0.2]
    else:
        risk_profiles = ["Conservative", "Moderate", "Income-Focused"]
        weights = [0.5, 0.3, 0.2]
    
    risk_profile = random.choices(risk_profiles, weights=weights)[0]
    
    # Investment experience
    investment_experience = min(years_employed, random.randint(1, 25))
    
    # Financial goals
    financial_goal = generate_investment_goals(age, risk_profile, occupation_sector)
    
    # Contact and location
    city = fake.city()
    state = fake.state()
    location = f"{city}, {state}"
    email = f"{first_name.lower()}.{last_name.lower()}@{fake.free_email_domain()}"
    phone = fake.phone_number()
    
    # Account details
    account_opened = fake.date_between(start_date='-15y', end_date='today')
    tenure_years = (datetime.now() - datetime.strptime(str(account_opened), '%Y-%m-%d')).days // 365
    
    # Investment products
    num_products = random.randint(2, 6)
    has_credit_card = 1 if random.random() > 0.3 else 0
    is_active = 1 if random.random() > 0.15 else 0
    
    # Tax bracket (estimated)
    if annual_income < 50000:
        tax_bracket = "12%"
    elif annual_income < 100000:
        tax_bracket = "22%"
    elif annual_income < 200000:
        tax_bracket = "24%"
    elif annual_income < 350000:
        tax_bracket = "32%"
    else:
        tax_bracket = "35%"
    
    # Liquidity needs
    liquidity_needs = random.choice(["Low", "Medium", "High"])
    
    # Time horizon
    if age < 40:
        time_horizon = "Long-term (20+ years)"
    elif age < 55:
        time_horizon = "Medium-term (10-20 years)"
    elif age < 65:
        time_horizon = "Short-term (5-10 years)"
    else:
        time_horizon = "Short-term (0-5 years)"
    
    # Generate portfolio
    portfolio = generate_portfolio(risk_profile, total_balance, age)
    
    # Marital status and dependents
    marital_status = random.choice(["Single", "Married", "Divorced", "Widowed"])
    if age < 30:
        dependents = random.randint(0, 1)
    elif age < 50:
        dependents = random.randint(0, 3)
    else:
        dependents = random.randint(0, 1)
    
    client = {
        "ClientId": str(uuid.uuid4())[:8],
        "FirstName": first_name,
        "LastName": last_name,
        "Email": email,
        "Phone": phone,
        "Age": age,
        "Gender": gender,
        "MaritalStatus": marital_status,
        "Dependents": dependents,
        "Location": location,
        "Occupation": job_title,
        "OccupationSector": occupation_sector,
        "YearsEmployed": years_employed,
        "AnnualIncome": annual_income,
        "TaxBracket": tax_bracket,
        "CreditScore": credit_score,
        "NetWorth": total_balance,
        "LiquidAssets": round(total_balance * random.uniform(0.6, 0.9), 2),
        "RiskProfile": risk_profile,
        "InvestmentExperience": f"{investment_experience} years",
        "FinancialGoal": financial_goal,
        "TimeHorizon": time_horizon,
        "LiquidityNeeds": liquidity_needs,
        "AccountOpenDate": str(account_opened),
        "TenureYears": tenure_years,
        "NumOfProducts": num_products,
        "HasCreditCard": has_credit_card,
        "IsActiveMember": is_active,
        "LastContactDate": str(fake.date_between(start_date='-90d', end_date='today')),
        "PreferredContactMethod": random.choice(["Email", "Phone", "Video Call", "In-Person"]),
        "Portfolio": portfolio,
        "Notes": f"Client since {account_opened.year}. {random.choice(['Highly engaged investor', 'Prefers quarterly reviews', 'Tech-savvy client', 'Values personal service', 'Long-term focused'])}"
    }
    
    return client

def generate_enhanced_clients(num_clients=50):
    """Generate multiple realistic clients"""
    clients = []
    
    print(f"Generating {num_clients} realistic clients with NASDAQ/NYSE portfolios...")
    
    for i in range(num_clients):
        client = generate_realistic_client()
        clients.append(client)
        if (i + 1) % 10 == 0:
            print(f"Generated {i + 1}/{num_clients} clients...")
    
    df = pd.DataFrame(clients)
    df.to_csv(OUTPUT_FILE, index=False)
    print(f"\nSuccessfully generated {num_clients} clients to {OUTPUT_FILE}")
    print(f"\nSample client data:")
    print(df[['FirstName', 'LastName', 'Age', 'Occupation', 'NetWorth', 'RiskProfile']].head())
    print(f"\nRisk Profile Distribution:")
    print(df['RiskProfile'].value_counts())
    print(f"\nOccupation Sector Distribution:")
    print(df['OccupationSector'].value_counts())

if __name__ == "__main__":
    generate_enhanced_clients(50)
>>>>>>> parent of 37a5995 (Commit)
=======
import pandas as pd
import random
import uuid
import json
from datetime import datetime, timedelta
from faker import Faker

fake = Faker()

# Output file path
OUTPUT_FILE = "data/clients.csv"

# NASDAQ and NYSE Stock Tickers - Categorized by Risk and Sector
NASDAQ_TECH_GROWTH = ["AAPL", "MSFT", "GOOGL", "META", "NVDA", "AMD", "TSLA", "NFLX", "AMZN", "ADBE"]
NASDAQ_BIOTECH = ["MRNA", "GILD", "REGN", "VRTX", "BIIB"]
NYSE_BLUE_CHIP = ["JPM", "BAC", "WMT", "JNJ", "PG", "KO", "PFE", "XOM", "CVX"]
NYSE_DIVIDEND = ["T", "VZ", "MO", "SO", "DUK"]
ETF_DIVERSIFIED = ["SPY", "QQQ", "IWM", "VTI", "VOO"]
ETF_SECTOR = ["XLF", "XLE", "XLK", "XLV", "XLY"]
ETF_BONDS = ["BND", "AGG", "TLT", "LQD"]
COMMODITIES = ["GLD", "SLV", "USO"]

# Investment Categories
INVESTMENT_CATEGORIES = {
    "Aggressive Growth": {
        "stocks": NASDAQ_TECH_GROWTH + NASDAQ_BIOTECH,
        "etfs": ["QQQ", "XLK"],
        "allocation": {"stocks": 0.75, "etfs": 0.20, "bonds": 0.05}
    },
    "Growth": {
        "stocks": NASDAQ_TECH_GROWTH + NYSE_BLUE_CHIP[:5],
        "etfs": ["SPY", "QQQ", "VTI"],
        "allocation": {"stocks": 0.60, "etfs": 0.30, "bonds": 0.10}
    },
    "Moderate": {
        "stocks": NYSE_BLUE_CHIP + NASDAQ_TECH_GROWTH[:5],
        "etfs": ETF_DIVERSIFIED + ETF_SECTOR[:2],
        "allocation": {"stocks": 0.45, "etfs": 0.35, "bonds": 0.20}
    },
    "Conservative": {
        "stocks": NYSE_BLUE_CHIP + NYSE_DIVIDEND,
        "etfs": ETF_DIVERSIFIED + ETF_BONDS,
        "allocation": {"stocks": 0.30, "etfs": 0.30, "bonds": 0.40}
    },
    "Income-Focused": {
        "stocks": NYSE_DIVIDEND + NYSE_BLUE_CHIP[:5],
        "etfs": ETF_BONDS + ["VYM", "SCHD"],
        "allocation": {"stocks": 0.25, "etfs": 0.25, "bonds": 0.50}
    }
}

# Occupation categories with typical salary ranges
OCCUPATIONS = {
    "Technology": {"titles": ["Software Engineer", "Data Scientist", "Product Manager", "CTO", "Tech Entrepreneur"], 
                   "salary_range": (80000, 350000)},
    "Finance": {"titles": ["Investment Banker", "Financial Analyst", "CFO", "Portfolio Manager", "Hedge Fund Manager"], 
                "salary_range": (90000, 500000)},
    "Healthcare": {"titles": ["Physician", "Surgeon", "Dentist", "Medical Director", "Healthcare Executive"], 
                   "salary_range": (150000, 450000)},
    "Legal": {"titles": ["Attorney", "Partner", "Corporate Counsel", "Judge"], 
              "salary_range": (100000, 400000)},
    "Business": {"titles": ["CEO", "VP Sales", "Marketing Director", "Consultant", "Business Owner"], 
                 "salary_range": (85000, 600000)},
    "Real Estate": {"titles": ["Real Estate Developer", "Property Manager", "Realtor", "Real Estate Investor"], 
                    "salary_range": (70000, 350000)},
    "Education": {"titles": ["Professor", "Dean", "School Administrator", "Education Consultant"], 
                  "salary_range": (60000, 180000)},
    "Retired": {"titles": ["Retired Executive", "Retired Professional", "Retired Entrepreneur"], 
                "salary_range": (0, 0)}
}

def generate_portfolio(risk_profile, total_balance, age):
    """Generate realistic portfolio based on risk profile and balance"""
    portfolio = {}
    category = INVESTMENT_CATEGORIES.get(risk_profile, INVESTMENT_CATEGORIES["Moderate"])
    
    # Adjust allocation based on age (older = more conservative)
    if age > 60:
        allocation = {"stocks": max(0.2, category["allocation"]["stocks"] - 0.15),
                     "etfs": category["allocation"]["etfs"] + 0.05,
                     "bonds": min(0.6, category["allocation"]["bonds"] + 0.10)}
    elif age < 35:
        allocation = {"stocks": min(0.85, category["allocation"]["stocks"] + 0.10),
                     "etfs": category["allocation"]["etfs"],
                     "bonds": max(0.05, category["allocation"]["bonds"] - 0.10)}
    else:
        allocation = category["allocation"]
    
    # Select stocks
    num_stocks = random.randint(4, 8)
    selected_stocks = random.sample(category["stocks"], min(num_stocks, len(category["stocks"])))
    
    # Select ETFs
    num_etfs = random.randint(2, 4)
    selected_etfs = random.sample(category["etfs"], min(num_etfs, len(category["etfs"])))
    
    # Allocate amounts
    stock_amount = total_balance * allocation["stocks"]
    etf_amount = total_balance * allocation["etfs"]
    
    # Distribute among stocks
    for stock in selected_stocks:
        weight = random.uniform(0.05, 0.25)
        portfolio[stock] = round(stock_amount * weight, 2)
    
    # Distribute among ETFs
    for etf in selected_etfs:
        weight = random.uniform(0.15, 0.35)
        portfolio[etf] = round(etf_amount * weight, 2)
    
    # Add bonds for conservative portfolios
    if allocation["bonds"] > 0.15:
        bond_etf = random.choice(ETF_BONDS)
        portfolio[bond_etf] = round(total_balance * allocation["bonds"], 2)
    
    return json.dumps(portfolio)

def generate_investment_goals(age, risk_profile, occupation_sector):
    """Generate realistic financial goals based on client profile"""
    if age < 35:
        goals = ["Wealth Accumulation", "Home Purchase", "Aggressive Growth", "Tech Portfolio Growth"]
    elif age < 50:
        goals = ["Retirement Planning", "Children's Education", "Wealth Growth", "Estate Planning"]
    elif age < 65:
        goals = ["Pre-Retirement Planning", "Income Generation", "Capital Preservation", "Legacy Planning"]
    else:
        goals = ["Capital Preservation", "Income Generation", "Estate Planning", "Charitable Giving"]
    
    if occupation_sector == "Retired":
        return "Income Generation"
    
    return random.choice(goals)

def generate_realistic_client():
    """Generate a single realistic client with detailed information"""
    
    # Basic demographics
    age = random.randint(25, 75)
    gender = random.choice(["Male", "Female"])
    first_name = fake.first_name_male() if gender == "Male" else fake.first_name_female()
    last_name = fake.last_name()
    
    # Occupation and income
    if age >= 65 and random.random() > 0.3:
        occupation_sector = "Retired"
    else:
        occupation_sector = random.choice(list(OCCUPATIONS.keys()))
    
    occupation_data = OCCUPATIONS[occupation_sector]
    job_title = random.choice(occupation_data["titles"])
    
    if occupation_sector == "Retired":
        annual_income = random.randint(40000, 120000)  # Pension/Social Security
        years_employed = 0
    else:
        salary_min, salary_max = occupation_data["salary_range"]
        annual_income = random.randint(salary_min, salary_max)
        years_employed = min(age - 22, random.randint(2, 30))
    
    # Financial metrics
    credit_score = random.randint(650, 850)
    
    # Portfolio value based on age and income
    if age < 35:
        balance_multiplier = random.uniform(0.5, 2.5)
    elif age < 50:
        balance_multiplier = random.uniform(2, 6)
    elif age < 65:
        balance_multiplier = random.uniform(4, 10)
    else:
        balance_multiplier = random.uniform(5, 15)
    
    total_balance = round(annual_income * balance_multiplier, 2)
    total_balance = max(50000, min(total_balance, 10000000))  # Cap between 50K and 10M
    
    # Risk profile based on age and occupation
    if age < 35:
        risk_profiles = ["Aggressive Growth", "Growth"]
        weights = [0.6, 0.4]
    elif age < 50:
        risk_profiles = ["Growth", "Moderate", "Aggressive Growth"]
        weights = [0.5, 0.3, 0.2]
    elif age < 65:
        risk_profiles = ["Moderate", "Growth", "Conservative"]
        weights = [0.5, 0.3, 0.2]
    else:
        risk_profiles = ["Conservative", "Moderate", "Income-Focused"]
        weights = [0.5, 0.3, 0.2]
    
    risk_profile = random.choices(risk_profiles, weights=weights)[0]
    
    # Investment experience
    investment_experience = min(years_employed, random.randint(1, 25))
    
    # Financial goals
    financial_goal = generate_investment_goals(age, risk_profile, occupation_sector)
    
    # Contact and location
    city = fake.city()
    state = fake.state()
    location = f"{city}, {state}"
    email = f"{first_name.lower()}.{last_name.lower()}@{fake.free_email_domain()}"
    phone = fake.phone_number()
    
    # Account details
    account_opened = fake.date_between(start_date='-15y', end_date='today')
    tenure_years = (datetime.now() - datetime.strptime(str(account_opened), '%Y-%m-%d')).days // 365
    
    # Investment products
    num_products = random.randint(2, 6)
    has_credit_card = 1 if random.random() > 0.3 else 0
    is_active = 1 if random.random() > 0.15 else 0
    
    # Tax bracket (estimated)
    if annual_income < 50000:
        tax_bracket = "12%"
    elif annual_income < 100000:
        tax_bracket = "22%"
    elif annual_income < 200000:
        tax_bracket = "24%"
    elif annual_income < 350000:
        tax_bracket = "32%"
    else:
        tax_bracket = "35%"
    
    # Liquidity needs
    liquidity_needs = random.choice(["Low", "Medium", "High"])
    
    # Time horizon
    if age < 40:
        time_horizon = "Long-term (20+ years)"
    elif age < 55:
        time_horizon = "Medium-term (10-20 years)"
    elif age < 65:
        time_horizon = "Short-term (5-10 years)"
    else:
        time_horizon = "Short-term (0-5 years)"
    
    # Generate portfolio
    portfolio = generate_portfolio(risk_profile, total_balance, age)
    
    # Marital status and dependents
    marital_status = random.choice(["Single", "Married", "Divorced", "Widowed"])
    if age < 30:
        dependents = random.randint(0, 1)
    elif age < 50:
        dependents = random.randint(0, 3)
    else:
        dependents = random.randint(0, 1)
    
    client = {
        "ClientId": str(uuid.uuid4())[:8],
        "FirstName": first_name,
        "LastName": last_name,
        "Email": email,
        "Phone": phone,
        "Age": age,
        "Gender": gender,
        "MaritalStatus": marital_status,
        "Dependents": dependents,
        "Location": location,
        "Occupation": job_title,
        "OccupationSector": occupation_sector,
        "YearsEmployed": years_employed,
        "AnnualIncome": annual_income,
        "TaxBracket": tax_bracket,
        "CreditScore": credit_score,
        "NetWorth": total_balance,
        "LiquidAssets": round(total_balance * random.uniform(0.6, 0.9), 2),
        "RiskProfile": risk_profile,
        "InvestmentExperience": f"{investment_experience} years",
        "FinancialGoal": financial_goal,
        "TimeHorizon": time_horizon,
        "LiquidityNeeds": liquidity_needs,
        "AccountOpenDate": str(account_opened),
        "TenureYears": tenure_years,
        "NumOfProducts": num_products,
        "HasCreditCard": has_credit_card,
        "IsActiveMember": is_active,
        "LastContactDate": str(fake.date_between(start_date='-90d', end_date='today')),
        "PreferredContactMethod": random.choice(["Email", "Phone", "Video Call", "In-Person"]),
        "Portfolio": portfolio,
        "Notes": f"Client since {account_opened.year}. {random.choice(['Highly engaged investor', 'Prefers quarterly reviews', 'Tech-savvy client', 'Values personal service', 'Long-term focused'])}"
    }
    
    return client

def generate_enhanced_clients(num_clients=50):
    """Generate multiple realistic clients"""
    clients = []
    
    print(f"Generating {num_clients} realistic clients with NASDAQ/NYSE portfolios...")
    
    for i in range(num_clients):
        client = generate_realistic_client()
        clients.append(client)
        if (i + 1) % 10 == 0:
            print(f"Generated {i + 1}/{num_clients} clients...")
    
    df = pd.DataFrame(clients)
    df.to_csv(OUTPUT_FILE, index=False)
    print(f"\nSuccessfully generated {num_clients} clients to {OUTPUT_FILE}")
    print(f"\nSample client data:")
    print(df[['FirstName', 'LastName', 'Age', 'Occupation', 'NetWorth', 'RiskProfile']].head())
    print(f"\nRisk Profile Distribution:")
    print(df['RiskProfile'].value_counts())
    print(f"\nOccupation Sector Distribution:")
    print(df['OccupationSector'].value_counts())

if __name__ == "__main__":
    generate_enhanced_clients(50)
>>>>>>> parent of 37a5995 (Commit)
