import google.generativeai as genai
import os
import json

# Configure API Key
# Ideally, this should be loaded from environment variables or a config file
# For the hackathon, we can ask the user to input it in the UI or set it here.
# We will check for the env var first.

def configure_genai(api_key):
    if api_key:
        genai.configure(api_key=api_key)
        return True
    return False

def get_portfolio_analysis(client_profile, market_summary, extended_data=None, api_key=None):
    """
    Generates a structured portfolio analysis using Gemini.
    Returns a JSON string.
    """
    if api_key:
        genai.configure(api_key=api_key)

    model = genai.GenerativeModel('gemini-2.5-flash')
    
    extended_info_str = json.dumps(extended_data, indent=2) if extended_data else "Not Available"

    prompt = f"""
    You are an elite Senior Wealth Manager AI.
    
    **Client Profile:**
    {json.dumps(client_profile, indent=2)}
    
    **Portfolio Data:**
    {market_summary}
    
    **Extended Data:**
    {extended_info_str}
    
    **Task:**
    Perform a Portfolio X-Ray Scan. Return the result strictly in JSON format.
    
    **JSON Structure:**
    {{
        "health_score": <int 0-100 representing overall portfolio health>,
        "executive_summary": "<string, max 80 words. A detailed, balanced 'average summary' describing the portfolio's overall standing, performance potential, and main strategic positioning.>",
        "risk_alignment": "<string: 'Perfectly Aligned' | 'Conservative Drift' | 'Aggressive Drift'>",
        "market_sentiment": "<string: 'Bullish' | 'Bearish' | 'Neutral'>",
        "top_opportunities": [
            {{"ticker": "<symbol>", "reason": "<very short reason, e.g. 'Near 52-wk low'>"}}
        ],
        "top_threats": [
             {{"ticker": "<symbol>", "reason": "<very short reason, e.g. 'Overbought RSI'>"}}
        ],
        "action_plan": [
            "<short actionable step 1>",
            "<short actionable step 2>",
            "<short actionable step 3>"
        ]
    }}
    
    IMPORTANT: Return ONLY the raw JSON content. Do not match markdown formatting or code blocks.
    """
    
    try:
        response = model.generate_content(prompt)
        text = response.text
        # Clean up if model adds backticks
        text = text.replace("```json", "").replace("```", "").strip()
        return text
    except Exception as e:
        return json.dumps({"error": f"Error generating analysis: {e}"})

def chat_with_agent(query, context, api_key=None):
    """
    Chat with the agent about a specific client context.
    """
    if api_key:
        genai.configure(api_key=api_key)

    model = genai.GenerativeModel('gemini-2.5-flash')
    
    prompt = f"""
    Context:
    {context}
    
    User Query: {query}
    
    Answer as a helpful Wealth Manager Assistant. Keep it concise.
    """
    
    try:
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        return f"Error responding to chat: {e}"

def analyze_news_impact(news_items, portfolio, api_key=None):
    """
    Analyzes news headlines to determine impact on the client's portfolio.
    """
    if api_key:
        genai.configure(api_key=api_key)
        
    model = genai.GenerativeModel('gemini-2.5-flash')
    
    prompt = f"""
    You are a Financial News Analyst.
    
    **Client Portfolio:**
    {json.dumps(portfolio, indent=2)}
    
    **Recent Market News:**
    {json.dumps(news_items, indent=2)}
    
    **Task:**
    1. Identify which news items are relevant to the portfolio holdings.
    2. Classify the sentiment of each relevant news item as POSITIVE, NEGATIVE, or NEUTRAL.
    3. Provide a one-sentence "Impact Summary" for the wealth manager.
    
    **Output Format:**
    Markdown table with columns: Ticker | News Title | Sentiment | Impact Summary
    """
    
    try:
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        return f"Error analyzing news: {e}"

def generate_meeting_agenda(client_profile, api_key=None):
    """
    Generates a meeting agenda and script for the wealth manager.
    """
    if api_key:
        genai.configure(api_key=api_key)

    model = genai.GenerativeModel('gemini-2.5-flash')
    
    prompt = f"""
    You are an expert Wealth Manager preparing for a client meeting.
    
    **Client Profile:**
    {json.dumps(client_profile, indent=2)}
    
    **Task:**
    Create a structured meeting agenda and a "Call Script".
    
    **Agenda Structure:**
    1. **Ice Breaker**: Personalized based on age/interests (infer from profile).
    2. **Portfolio Review**: High-level performance summary.
    3. **Goal Check-in**: Specific discussion points for their goal ({client_profile.get('FinancialGoal')}).
    4. **Action Items**: 2-3 proposed changes or products to discuss.
    
    **Tone:** Professional, empathetic, and proactive.
    """
    
    try:
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        return f"Error generating agenda: {e}"

def run_scenario_simulation(portfolio, scenario, client_profile, api_key=None):
    """
    Simulates a market scenario and generates a rescue plan.
    Returns a Markdown string with Impact Analysis and Actionable Plan.
    """
    if api_key:
        genai.configure(api_key=api_key)
    
    model = genai.GenerativeModel('gemini-2.5-flash')
    
    prompt = f"""
    You are an expert Risk Manager and Agentic AI for a Wealth Management firm.
    
    CLIENT PROFILE:
    {json.dumps(client_profile, indent=2)}
    
    CURRENT PORTFOLIO:
    {json.dumps(portfolio, indent=2)}
    
    SCENARIO TO SIMULATE:
    "{scenario}"
    
    YOUR TASK:
    1. **Impact Calculation:** Estimate the percentage drop/gain for EACH holding based on the scenario. Calculate the total projected loss in Dollars ($).
    2. **Rescue Plan:** Propose specific, actionable trades to mitigate this risk immediately.
    
    OUTPUT FORMAT (Markdown):
    ## 📉 Scenario Impact Analysis
    **Scenario:** "{scenario}"
    
    **Projected Portfolio Impact:**
    *   **Total Projected Loss:** $[Amount]
    *   **New Portfolio Value:** $[Amount]
    *   **Risk Score Change:** [Old] -> [New]
    
    ### Holding-Level Impact
    | Ticker | Current Value | Est. Change (%) | Est. New Value |
    | :--- | :--- | :--- | :--- |
    | [Ticker] | $[Value] | [+/- %] | $[Value] |
    ...
    
    ## 🛡️ "Rescue Plan" Recommendations
    *Actionable trades to protect the client.*
    
    *   **[ACTION: SELL/BUY]** [Ticker] - [Amount/Percentage]
        *   *Reasoning:* [Why?]
    *   ...
    
    ## 📧 Draft Client Communication
    *Subject: Protection Strategy regarding [Scenario]*
    
    "Dear {client_profile.get('Surname')}, given the potential for [Scenario], I've analyzed your portfolio. We project a potential impact of [Loss Amount]. However, I have a proactive plan to reduce this risk..."
    """
    
    try:
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        return f"Error running simulation: {e}"
