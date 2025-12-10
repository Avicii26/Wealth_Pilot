import os
from dotenv import load_dotenv
from utils.crew_agent import run_crew_analysis
import json

# Load environment variables
load_dotenv()

# Test data
client_profile = {
    "FirstName": "John",
    "LastName": "Doe",
    "Age": 45,
    "RiskProfile": "Moderate",
    "FinancialGoal": "Retirement Planning"
}

portfolio = {
    "AAPL": 50000,
    "GOOGL": 30000,
    "MSFT": 20000
}

market_data = "Sample market data for testing"

api_key = os.getenv("GOOGLE_API_KEY")

print("Testing Crew Agent Analysis...")
print("=" * 50)

if not api_key:
    print("ERROR: No API key found in .env file")
else:
    print(f"API Key loaded: {api_key[:10]}...")
    
    def status_update(msg):
        print(f"Status: {msg}")
    
    results = run_crew_analysis(
        client_profile, 
        portfolio, 
        market_data, 
        api_key=api_key,
        status_callback=status_update
    )
    
    print("\n" + "=" * 50)
    print("RESULTS:")
    print("=" * 50)
    
    if isinstance(results, dict):
        for agent_role, output in results.items():
            print(f"\n--- {agent_role} ---")
            print(output)
            print()
    else:
        print(f"ERROR: Unexpected result type: {type(results)}")
        print(results)
