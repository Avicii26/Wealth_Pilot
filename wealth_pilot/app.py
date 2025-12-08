import streamlit as st
import pandas as pd
import os
from dotenv import load_dotenv
from utils.ai_agent import configure_genai

# View Imports
from views.dashboard import render_dashboard
from views.client_view import render_client_view
from views.market import render_market_intelligence
from views.chatbot import render_chatbot

# Load environment variables
load_dotenv()

# Page Config
st.set_page_config(page_title="WealthPilot | Accenture", layout="wide", page_icon="📈")

# Custom CSS for Accenture-like feel
st.markdown("""
    <style>
    .main {
        background-color: #f5f5f5;
    }
    .stButton>button {
        background-color: #A100FF;
        color: white;
        border-radius: 5px;
    }
    .metric-card {
        background-color: white;
        padding: 20px;
        border-radius: 10px;
        box-shadow: 0 2px 5px rgba(0,0,0,0.1);
    }
    </style>
    """, unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.image("https://upload.wikimedia.org/wikipedia/commons/c/cd/Accenture.svg", width=150)
    st.title("WealthPilot")
    st.markdown("---")
    page = st.radio("Navigation", ["Dashboard", "Client View", "Market Intelligence", "🤖 AI Chatbot"])
    st.markdown("---")
    
    # API Key Logic - Load from environment only
    env_api_key = os.getenv("GOOGLE_API_KEY")
    if env_api_key:
        api_key = env_api_key
        st.success("✅ API Key Loaded from Environment")
        configure_genai(api_key)
    else:
        api_key = None
        st.error("❌ API Key not found. Please add GOOGLE_API_KEY to .env file")


# Session State Initialization
if 'ai_analysis' not in st.session_state:
    st.session_state['ai_analysis'] = None
if 'news_impact' not in st.session_state:
    st.session_state['news_impact'] = None
if 'meeting_agenda' not in st.session_state:
    st.session_state['meeting_agenda'] = None
if 'chat_history' not in st.session_state:
    st.session_state['chat_history'] = []
if 'chatbot_context' not in st.session_state:
    st.session_state['chatbot_context'] = None

# Load Data
@st.cache_data
def load_data():
    if not os.path.exists("data/clients.csv"):
        st.error("Data not found. Please run data generation script.")
        return pd.DataFrame()
    return pd.read_csv("data/clients.csv")

df_clients = load_data()


# Page Routing
if page == "Dashboard":
    render_dashboard(df_clients)
elif page == "Client View":
    render_client_view(df_clients, api_key)
elif page == "Market Intelligence":
    render_market_intelligence()
elif page == "🤖 AI Chatbot":
    render_chatbot(df_clients, api_key)
