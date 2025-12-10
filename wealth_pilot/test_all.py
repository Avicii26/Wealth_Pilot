"""
Comprehensive Test Suite for WealthPilot Application
Tests all major components and functionality
"""

import os
import sys
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

print("=" * 60)
print("WEALTHPILOT - COMPREHENSIVE TEST SUITE")
print("=" * 60)

# Test 1: Environment Setup
print("\n[TEST 1] Environment Configuration")
print("-" * 60)
api_key = os.getenv("GOOGLE_API_KEY")
if api_key:
    print(f"[PASS] API Key loaded: {api_key[:10]}...")
else:
    print("[FAIL] API Key not found in .env file")
    sys.exit(1)

# Test 2: Module Imports
print("\n[TEST 2] Module Imports")
print("-" * 60)
try:
    import streamlit as st
    print("[PASS] streamlit")
except ImportError as e:
    print(f"[FAIL] streamlit: {e}")

try:
    import pandas as pd
    print("[PASS] pandas")
except ImportError as e:
    print(f"[FAIL] pandas: {e}")

try:
    import plotly.express as px
    print("[PASS] plotly")
except ImportError as e:
    print(f"[FAIL] plotly: {e}")

try:
    import yfinance as yf
    print("[PASS] yfinance")
except ImportError as e:
    print(f"[FAIL] yfinance: {e}")

try:
    import google.generativeai as genai
    print("[PASS] google-generativeai")
except ImportError as e:
    print(f"[FAIL] google-generativeai: {e}")

try:
    from dotenv import load_dotenv
    print("[PASS] python-dotenv")
except ImportError as e:
    print(f"[FAIL] python-dotenv: {e}")

# Test 3: Custom Module Imports
print("\n[TEST 3] Custom Module Imports")
print("-" * 60)
try:
    from utils.ai_agent import get_portfolio_analysis, chat_with_agent
    print("[PASS] utils.ai_agent")
except ImportError as e:
    print(f"[FAIL] utils.ai_agent: {e}")

try:
    from utils.crew_agent import run_crew_analysis
    print("[PASS] utils.crew_agent")
except ImportError as e:
    print(f"[FAIL] utils.crew_agent: {e}")

try:
    from utils.market_data import get_market_data
    print("[PASS] utils.market_data")
except ImportError as e:
    print(f"[FAIL] utils.market_data: {e}")

try:
    from views.dashboard import render_dashboard
    print("[PASS] views.dashboard")
except ImportError as e:
    print(f"[FAIL] views.dashboard: {e}")

try:
    from views.client_view import render_client_view
    print("[PASS] views.client_view")
except ImportError as e:
    print(f"[FAIL] views.client_view: {e}")

try:
    from views.chatbot import render_chatbot
    print("[PASS] views.chatbot")
except ImportError as e:
    print(f"[FAIL] views.chatbot: {e}")

try:
    from views.market import render_market_intelligence
    print("[PASS] views.market")
except ImportError as e:
    print(f"[FAIL] views.market: {e}")

# Test 4: Data Files
print("\n[TEST 4] Data Files")
print("-" * 60)
if os.path.exists("data/clients.csv"):
    print("[PASS] data/clients.csv exists")
    try:
        df = pd.read_csv("data/clients.csv")
        print(f"[PASS] Loaded {len(df)} client records")
    except Exception as e:
        print(f"[FAIL] Error reading clients.csv: {e}")
else:
    print("[FAIL] data/clients.csv not found")

# Test 5: API Connection Test
print("\n[TEST 5] Google Gemini API Connection")
print("-" * 60)
try:
    genai.configure(api_key=api_key)
    model = genai.GenerativeModel('gemini-2.0-flash-exp')
    response = model.generate_content("Say 'API test successful' in exactly 3 words")
    print(f"[PASS] API Response: {response.text[:50]}...")
except Exception as e:
    print(f"[FAIL] API Connection: {e}")

# Test 6: Market Data Test
print("\n[TEST 6] Market Data Retrieval")
print("-" * 60)
try:
    from utils.market_data import get_market_data
    test_tickers = ["AAPL", "GOOGL"]
    market_data = get_market_data(test_tickers)
    if not market_data.empty:
        print(f"[PASS] Retrieved data for {len(market_data)} tickers")
        print(f"       Columns: {list(market_data.columns)}")
    else:
        print("[WARN] Market data returned empty (may be due to market hours)")
except Exception as e:
    print(f"[FAIL] Market Data: {e}")

# Test 7: Crew Agent Test
print("\n[TEST 7] Investment Committee (Crew Agents)")
print("-" * 60)
try:
    from utils.crew_agent import run_crew_analysis
    
    test_client = {
        "FirstName": "Test",
        "LastName": "User",
        "Age": 40,
        "RiskProfile": "Moderate",
        "FinancialGoal": "Retirement"
    }
    
    test_portfolio = {
        "AAPL": 10000,
        "GOOGL": 5000
    }
    
    print("[INFO] Running crew analysis (this may take 30-60 seconds)...")
    results = run_crew_analysis(
        test_client,
        test_portfolio,
        "Test market data",
        api_key=api_key
    )
    
    if isinstance(results, dict):
        print("[PASS] Crew analysis returned dictionary")
        print(f"       Agents: {list(results.keys())}")
        for agent_name, output in results.items():
            print(f"       - {agent_name}: {len(output)} characters")
    else:
        print(f"[FAIL] Unexpected result type: {type(results)}")
        
except Exception as e:
    print(f"[FAIL] Crew Agent: {e}")

# Test 8: File Structure
print("\n[TEST 8] Project Structure")
print("-" * 60)
required_files = [
    "app.py",
    ".env",
    "requirements.txt",
    "utils/ai_agent.py",
    "utils/crew_agent.py",
    "utils/market_data.py",
    "views/dashboard.py",
    "views/client_view.py",
    "views/chatbot.py",
    "views/market.py"
]

for file_path in required_files:
    if os.path.exists(file_path):
        print(f"[PASS] {file_path}")
    else:
        print(f"[FAIL] {file_path} missing")

# Final Summary
print("\n" + "=" * 60)
print("TEST SUITE COMPLETED")
print("=" * 60)
print("\nNext Steps:")
print("1. Run the app: streamlit run app.py")
print("2. Navigate to: http://localhost:8501")
print("3. Test all features in the UI")
print("\n")
