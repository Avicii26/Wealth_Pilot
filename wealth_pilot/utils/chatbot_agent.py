import google.generativeai as genai
import json
from datetime import datetime
import numpy as np

def convert_to_serializable(obj):
    """
    Convert numpy/pandas types to native Python types for JSON serialization.
    """
    if isinstance(obj, dict):
        return {key: convert_to_serializable(value) for key, value in obj.items()}
    elif isinstance(obj, list):
        return [convert_to_serializable(item) for item in obj]
    elif isinstance(obj, (np.integer, np.int64)):
        return int(obj)
    elif isinstance(obj, (np.floating, np.float64)):
        return float(obj)
    elif isinstance(obj, np.ndarray):
        return obj.tolist()
    elif hasattr(obj, 'item'):  # For numpy scalars
        return obj.item()
    else:
        return obj

def create_chatbot_agent(api_key=None):
    """
    Creates a conversational AI bot agent for WealthPilot users.
    This bot can answer questions about investments, portfolios, and financial planning.
    """
    if api_key:
        genai.configure(api_key=api_key)
    
    # System instruction for the chatbot
    system_instruction = """
    You are WealthBot, an intelligent AI assistant for WealthPilot - a wealth management platform.
    
    Your role is to help users with:
    1. Investment questions and market insights
    2. Portfolio analysis and recommendations
    3. Financial planning guidance
    4. Risk assessment and management
    5. General wealth management queries
    
    Guidelines:
    - Be professional, friendly, and helpful
    - Provide accurate, actionable financial insights
    - Use simple language to explain complex concepts
    - Always remind users that you're an AI assistant and recommend consulting with their wealth manager for personalized advice
    - Stay focused on wealth management, investing, and financial planning topics
    - If asked about specific stocks, provide balanced analysis
    - Use emojis sparingly to make conversations engaging
    
    Current date: {current_date}
    
    Remember: You are NOT providing personalized financial advice. You're an educational and informational assistant.
    """.format(current_date=datetime.now().strftime("%B %d, %Y"))
    
    model = genai.GenerativeModel(
        'gemini-2.5-flash',
        system_instruction=system_instruction
    )
    
    return model

def chat_with_bot(user_message, chat_history=None, context=None, api_key=None):
    """
    Process a user message and return bot response.
    
    Args:
        user_message: The user's question/message
        chat_history: List of previous messages (optional)
        context: Additional context like client portfolio, market data (optional)
        api_key: Gemini API key
    
    Returns:
        Bot's response as a string
    """
    if api_key:
        genai.configure(api_key=api_key)
    
    model = create_chatbot_agent(api_key)
    
    # Build conversation context
    conversation_parts = []
    
    # Add context if provided
    if context:
        # Convert context to JSON-serializable format
        serializable_context = convert_to_serializable(context)
        context_message = f"\n\n**Context Information:**\n{json.dumps(serializable_context, indent=2)}\n"
        conversation_parts.append(context_message)
    
    # Add chat history if provided
    if chat_history:
        for msg in chat_history:
            conversation_parts.append(f"{msg['role']}: {msg['content']}")
    
    # Add current user message
    conversation_parts.append(f"User: {user_message}")
    
    full_prompt = "\n".join(conversation_parts)
    
    try:
        response = model.generate_content(full_prompt)
        return response.text
    except Exception as e:
        return f"I apologize, but I encountered an error: {str(e)}. Please try again or rephrase your question."

def get_investment_advice(query, portfolio_data=None, risk_profile=None, api_key=None):
    """
    Get specific investment advice based on user query and portfolio.
    
    Args:
        query: User's investment question
        portfolio_data: Current portfolio holdings (dict)
        risk_profile: User's risk profile (string)
        api_key: Gemini API key
    
    Returns:
        Investment advice as a string
    """
    if api_key:
        genai.configure(api_key=api_key)
    
    model = genai.GenerativeModel('gemini-2.5-flash')
    
    context = {
        "query": query,
        "portfolio": portfolio_data if portfolio_data else "Not provided",
        "risk_profile": risk_profile if risk_profile else "Not specified"
    }
    
    prompt = f"""
    You are a knowledgeable investment advisor AI assistant.
    
    User Query: {query}
    
    Portfolio Holdings: {json.dumps(portfolio_data, indent=2) if portfolio_data else "Not provided"}
    Risk Profile: {risk_profile if risk_profile else "Not specified"}
    
    Provide helpful, balanced investment guidance. Include:
    1. Direct answer to the query
    2. Key considerations
    3. Potential risks
    4. Next steps or recommendations
    
    Keep response concise (max 200 words) and actionable.
    
    Remember to mention this is educational information and not personalized financial advice.
    """
    
    try:
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        return f"Error generating advice: {str(e)}"

def analyze_market_sentiment(ticker, api_key=None):
    """
    Analyze market sentiment for a specific ticker.
    
    Args:
        ticker: Stock ticker symbol
        api_key: Gemini API key
    
    Returns:
        Market sentiment analysis
    """
    if api_key:
        genai.configure(api_key=api_key)
    
    model = genai.GenerativeModel('gemini-2.5-flash')
    
    prompt = f"""
    Provide a brief market sentiment analysis for {ticker}.
    
    Include:
    1. Current market sentiment (Bullish/Bearish/Neutral)
    2. Key factors influencing the stock
    3. Short-term outlook (1-3 months)
    4. Risk factors to watch
    
    Keep it concise (max 150 words) and balanced.
    Base your analysis on general market knowledge, not real-time data.
    """
    
    try:
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        return f"Error analyzing sentiment: {str(e)}"

def explain_financial_concept(concept, api_key=None):
    """
    Explain a financial concept in simple terms.
    
    Args:
        concept: Financial term or concept to explain
        api_key: Gemini API key
    
    Returns:
        Simple explanation
    """
    if api_key:
        genai.configure(api_key=api_key)
    
    model = genai.GenerativeModel('gemini-2.5-flash')
    
    prompt = f"""
    Explain the financial concept "{concept}" in simple, easy-to-understand language.
    
    Structure:
    1. Definition (1-2 sentences)
    2. Why it matters (1-2 sentences)
    3. Simple example
    4. Key takeaway
    
    Use analogies if helpful. Keep it under 150 words.
    """
    
    try:
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        return f"Error explaining concept: {str(e)}"

def get_portfolio_suggestions(current_portfolio, risk_profile, goals, api_key=None):
    """
    Get portfolio optimization suggestions.
    
    Args:
        current_portfolio: Dict of current holdings
        risk_profile: User's risk profile
        goals: Financial goals
        api_key: Gemini API key
    
    Returns:
        Portfolio suggestions
    """
    if api_key:
        genai.configure(api_key=api_key)
    
    model = genai.GenerativeModel('gemini-2.5-flash')
    
    prompt = f"""
    Analyze this investment portfolio and provide optimization suggestions.
    
    Current Portfolio:
    {json.dumps(current_portfolio, indent=2)}
    
    Risk Profile: {risk_profile}
    Financial Goals: {goals}
    
    Provide:
    1. Portfolio Assessment (diversification, risk alignment)
    2. 3 Specific Suggestions for improvement
    3. Sectors or assets to consider
    4. Rebalancing recommendations
    
    Format as a structured analysis. Keep it actionable and under 250 words.
    """
    
    try:
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        return f"Error generating suggestions: {str(e)}"
