<<<<<<< HEAD
<<<<<<< HEAD
<<<<<<< HEAD
<<<<<<< HEAD
=======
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
>>>>>>> 635d0a469af7594514edd0313a72229818b0f5a5
=======
import streamlit as st
import pandas as pd
import json
import os
import plotly.express as px
from utils.market_data import get_market_data, get_market_news, get_ticker_history, get_ticker_info, get_extended_market_info
from utils.ai_agent import configure_genai, get_portfolio_analysis, chat_with_agent, analyze_news_impact, generate_meeting_agenda, run_scenario_simulation
from utils.crew_agent import run_crew_analysis
from utils.chatbot_agent import chat_with_bot, get_investment_advice, explain_financial_concept, get_portfolio_suggestions
from dotenv import load_dotenv

# Load environment variables
load_dotenv()


# Page Config
st.set_page_config(page_title="WealthPilot | Accenture", layout="wide", page_icon="📈")

# Define the dialog function (must be at module level or before use)
# Define the dialog function (must be at module level or before use)
@st.dialog("💬 AI Client Assistant", width="large") 
def open_ai_assistant(client_data, portfolio_data, api_key):
    # Setup styles for the modal
    st.markdown("""
        <style>
        div[data-testid="stDialog"] div[role="dialog"] {
            width: 80vw; /* Attempt to make it wider via CSS fallback */
        }
        </style>
    """, unsafe_allow_html=True)

    # Initialize chat history
    if "popup_chat_history" not in st.session_state:
        st.session_state.popup_chat_history = []
        # Concise greeting
        st.session_state.popup_chat_history.append({
            "role": "model", 
            "content": "Hello! I'm ready to assist with this portfolio. click a suggestion below or type your question."
        })

    # --- Suggested Questions (Real-Time Scenarios) ---
    st.markdown("##### � Quick Actions: Real-Time Scenarios")
    
    # Helper to handle button click
    def ask_question(q):
        st.session_state.popup_chat_history.append({"role": "user", "content": q})
        st.session_state['trigger_response'] = q
    
    # 2 rows of 3 buttons
    r1c1, r1c2, r1c3 = st.columns(3)
    with r1c1:
        if st.button("📰 Audit News Impact", use_container_width=True, help="Check for negative news on top holdings today", key="btn_news_audit"):
             ask_question("Scan for any negative news or controversies regarding the top 3 holdings in this portfolio today. How should we react?")
             st.rerun()
    with r1c2:
        if st.button("📉 Market Drop Simulation", use_container_width=True, help="Simulate a 5% market drop", key="btn_drop_sim"):
             ask_question("If the S&P 500 drops 5% today, which assets in this portfolio will likely suffer the most? Estimate the impact.")
             st.rerun()
    with r1c3:
        if st.button("⚖️ Check Risk Drift", use_container_width=True, help="Is the portfolio too risky?", key="btn_risk_drift"):
             ask_question("Analyze if the current asset allocation has drifted from the client's 'Moderate' risk profile. Are we over-exposed to Tech?")
             st.rerun()
             
    r2c1, r2c2, r2c3 = st.columns(3)
    with r2c1:
        if st.button("🗓️ Pre-Meeting Brief", use_container_width=True, help="Prepare for a client call", key="btn_meet_prep"):
             ask_question("I have a call with this client in 10 mins. Give me a 3-point agenda focusing on their recent performance and a new investment idea.")
             st.rerun()
    with r2c2:
        if st.button("💸 Tax Loss Harvesting", use_container_width=True, help="Look for tax efficiency", key="btn_tax_loss"):
             ask_question("Identify potential candidates for tax-loss harvesting in this portfolio based on typical market performance (assume current prices).")
             st.rerun()
    with r2c3:
        if st.button("🔎 Competitor Analysis", use_container_width=True, help("Compare top holding to peers", key="btn_comp_anal")):
             ask_question("Take the largest single stock holding here and compare its recent performance against its top 2 competitors.")
             st.rerun()

    st.markdown("---")

    # Display chat messages (Scrollable container usually handled by Streamlit automatically)
    for msg in st.session_state.popup_chat_history:
        role = msg["role"]
        display_role = "assistant" if role == "model" or role == "bot" else "user"
        with st.chat_message(display_role):
            st.write(msg["content"])

    # Handle Triggered Response (from Buttons)
    if st.session_state.get('trigger_response'):
        prompt = st.session_state['trigger_response']
        del st.session_state['trigger_response'] # Clear trigger
        
        # Don't show user message again if it's already in history (which we did above)
        # But we need to generate response
        with st.chat_message("assistant"):
            with st.spinner("Analyzing context..."):
                context_str = f"""
                You are a sophisticated AI Wealth Assistant.
                **Current Focus:**
                Client: {client_data}
                Portfolio: {portfolio_data}
                **User Persona:** Wealth Manager.
                **Goal:** detailed, accurate, safe financial insights.
                """
                from utils.ai_agent import chat_with_agent
                response = chat_with_agent(prompt, context_str)
                st.write(response)
                st.session_state.popup_chat_history.append({"role": "model", "content": response})


    # Chat Input (Bottom)
    if prompt := st.chat_input("Ask about this client's portfolio..."):
        st.session_state.popup_chat_history.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.write(prompt)
            
        with st.chat_message("assistant"):
            with st.spinner("Analyzing context..."):
                # Construct focused context
                context_str = f"""
                You are a sophisticated AI Wealth Assistant.
                
                **Current Focus:**
                Client: {client_data}
                Portfolio: {portfolio_data}
                
                **User Persona:**
                The user is a Wealth Manager asking about this client, OR asking to simulate a response for the client.
                
                **Goal:**
                Provide detailed, accurate, and safe financial insights based on the provided portfolio.
                Address concerns about market analysis and client specifics.
                """
                
                from utils.ai_agent import chat_with_agent
                
                response = chat_with_agent(prompt, context_str)
                st.write(response)
                st.session_state.popup_chat_history.append({"role": "model", "content": response})
    
    # Footer tools
    col_clear, col_close = st.columns([1, 4])
    with col_clear:
        if st.button("🧹 Clear", help("Clear chat history")):
            st.session_state.popup_chat_history = []
            st.rerun()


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

if page == "Dashboard":
    st.title("Wealth Manager Dashboard")
    
    # Determine which data structure we're using
    is_new_structure = 'NetWorth' in df_clients.columns
    balance_col = 'NetWorth' if is_new_structure else 'Balance'
    id_col = 'ClientId' if is_new_structure else 'CustomerId'
    name_col = 'LastName' if is_new_structure else 'Surname'
    
    # Top Metrics
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("Total Clients", len(df_clients))
    with col2:
        total_aum = df_clients[balance_col].sum()
        st.metric("Total AUM", f"${total_aum:,.0f}")
    with col3:
        # Calculate average risk score
        risk_dist = df_clients['RiskProfile'].value_counts()
        avg_risk = "Balanced"  # Default
        if 'Moderate' in risk_dist.index:
            avg_risk = "Moderate"
        st.metric("Avg Risk Profile", avg_risk)
    with col4:
        if 'CreditScore' in df_clients.columns:
            churn_risk = df_clients[df_clients['CreditScore'] < 600].shape[0]
            st.metric("Low Credit Clients", churn_risk, delta_color="inverse")
        else:
            st.metric("Active Clients", df_clients['IsActiveMember'].sum() if 'IsActiveMember' in df_clients.columns else len(df_clients))

    st.markdown("### Client Overview")
    
    # Filter
    filter_risk = st.multiselect("Filter by Risk Profile", df_clients['RiskProfile'].unique())
    if filter_risk:
        filtered_df = df_clients[df_clients['RiskProfile'].isin(filter_risk)]
    else:
        filtered_df = df_clients
    
    # Display appropriate columns based on data structure
    if is_new_structure:
        display_cols = [id_col, 'FirstName', name_col, 'Age', 'Occupation', balance_col, 'RiskProfile', 'FinancialGoal']
        display_df = filtered_df[display_cols].copy()
        display_df = display_df.rename(columns={balance_col: 'Net Worth'})
    else:
        display_cols = [id_col, name_col, 'Age', balance_col, 'RiskProfile', 'FinancialGoal']
        display_df = filtered_df[display_cols].copy()
        display_df = display_df.rename(columns={balance_col: 'Balance'})
    
    st.dataframe(display_df, use_container_width=True)
    
    # Charts
    c1, c2 = st.columns(2)
    with c1:
        fig_risk = px.pie(df_clients, names='RiskProfile', title='Client Risk Distribution', hole=0.4)
        st.plotly_chart(fig_risk, use_container_width=True)
    with c2:
        # Geography chart - handle both structures
        if 'Location' in df_clients.columns:
            # Extract state from location for new structure
            df_clients['State'] = df_clients['Location'].str.split(',').str[-1].str.strip()
            fig_geo = px.bar(df_clients, x='State', y=balance_col, title='AUM by State')
        elif 'Geography' in df_clients.columns:
            fig_geo = px.bar(df_clients, x='Geography', y=balance_col, title='AUM by Geography')
        else:
            # Fallback: show by risk profile
            fig_geo = px.bar(df_clients, x='RiskProfile', y=balance_col, title='AUM by Risk Profile')
        st.plotly_chart(fig_geo, use_container_width=True)
elif page == "Client View":
    st.title("💼 Client Portfolio Command Center")
    st.markdown("##### *Strategic oversight and decision support system.*")
    st.markdown("---")

    # Determine data structure
    is_new_structure = 'ClientId' in df_clients.columns
    id_col = 'ClientId' if is_new_structure else 'CustomerId'
    
    # Client Selection Wrapper
    with st.container():
        # Layout: Selector (Left/Middle) | Spacer | Button (Far Right)
        col_sel, col_space, col_btn = st.columns([2, 2, 1])
        
        with col_sel:
            if is_new_structure:
                client_options = df_clients[id_col].astype(str) + " - " + df_clients['FirstName'] + " " + df_clients['LastName']
            else:
                client_options = df_clients[id_col].astype(str) + " - " + df_clients['Surname']
            
            client_id = st.selectbox("Select Client Account", client_options)
            selected_id = client_id.split(" - ")[0]
            
            # Ensure safe comparison by casting ID column to string
            client = df_clients[df_clients[id_col].astype(str) == selected_id].iloc[0]

        with col_btn:
            # Floating Action Button / Pop-up Trigger - Aligned to bottom of column to match selectbox
            st.write("") 
            st.write("") 
            if st.button("💬 Open AI Assistant", key="btn_ai_assist", help="Open AI Assistant", type="primary", use_container_width=True):
                 open_ai_assistant(client.to_dict(), json.loads(client['Portfolio']), api_key)

    # ---------------------------------------------------------
    # 1. High-Level Metrics Dashboard
    # ---------------------------------------------------------
    
    # Calculate some derived metrics for display
    portfolio = json.loads(client['Portfolio'])
    total_value = sum(portfolio.values())
    cash_est = total_value * 0.05 # Simulate 5% cash position for demo
    equity_est = total_value * 0.95
    
    m1, m2, m3, m4 = st.columns(4)
    with m1:
        st.metric("Total Assets (AUM)", f"${total_value:,.0f}", delta="+2.4% (MTD)")
    with m2:
        st.metric("Risk Profile", client['RiskProfile'], delta="Aligned")
    with m3:
        st.metric("Cash Position (Est.)", f"${cash_est:,.0f}", delta="-1.2%")
    with m4:
        st.metric("Financial Goal", client['FinancialGoal'][:15]+"...")

    st.markdown("###") # Spacer

    # ---------------------------------------------------------
    # 2. Main Workspace Layout
    # ---------------------------------------------------------
    col_left, col_right = st.columns([1, 2])

    # LEFT COLUMN: Client Snapshot & Holdings
    with col_left:
        with st.expander("👤 Client Profile Card", expanded=True):
            if is_new_structure:
                st.write(f"**Name:** {client['FirstName']} {client['LastName']}")
                st.write(f"**Age:** {client['Age']} | **State:** {client.get('Location', 'Unknown').split(',')[-1]}")
                st.write(f"**Occupation:** {client['Occupation']}")
                st.write(f"**Email:** {client['Email']}")
                st.write(f"**Phone:** {client['Phone']}")
            else:
                st.write(f"**Surname:** {client['Surname']}")
                st.write(f"**Credit Score:** {client['CreditScore']}")
            
            st.info(f"**Notes:** Long-term relationship. Prefers weekly updates.")

        st.subheader("📊 Asset Allocation")
        
        # Enrich Data for Table/Chart
        p_data = []
        
        # Fetch Real-Time Data (Batch)
        rt_tickers = list(portfolio.keys())
        rt_data = get_market_data(rt_tickers)
        
        for ticker, amount in portfolio.items():
            info = get_ticker_info(ticker)
            
            # Get real-time stats if available
            current_price = 0.0
            day_change = 0.0
            if not rt_data.empty and ticker in rt_data['Ticker'].values:
                row = rt_data[rt_data['Ticker'] == ticker].iloc[0]
                current_price = row['Price']
                day_change = row['PctChange']
            
            p_data.append({
                "Ticker": ticker,
                "Name": info['Name'],
                "Category": info['Category'],
                "Allocation": (amount/total_value)*100,
                "Value": amount,
                "Price": current_price,
                "Change": day_change
            })
        df_port = pd.DataFrame(p_data)

        # Donut Chart
        fig = px.pie(df_port, values='Value', names='Category', hole=0.6, color_discrete_sequence=px.colors.qualitative.Prism)
        fig.update_layout(showlegend=False, margin=dict(t=0, b=0, l=0, r=0), height=200)
        # Add text in center
        fig.add_annotation(text=f"{len(portfolio)}<br>Assets", showarrow=False, font_size=14)
        st.plotly_chart(fig, use_container_width=True)



    # RIGHT COLUMN: Strategy & Intelligence
    with col_right:
        st.subheader("🧠 Strategic Planning Engine")
        
        # Tabs for different Manager Actions
        tab_intel, tab_news, tab_sim, tab_crew = st.tabs([
            "🔍 Portfolio X-Ray", 
            "📰 Market Impact", 
            "⚠️ Stress Test", 
            "🧙‍♂️ Investment Committee"
        ])

        # --- Tab 1: AI Analysis (Portfolio X-Ray) ---
        with tab_intel:
            st.markdown("#### AI Health Check")
            st.caption("Generate an instant analysis of the portfolio against the client's goals.")
            
            if st.button("Run X-Ray Scan", type="primary"):
                with st.spinner("Analyzing diversification"):
                    tickers = list(portfolio.keys())
                    # 1. Basic Market Snapshot
                    market_summary = get_market_data(tickers).to_string()
                    # 2. Deep Dive Data (52wk, Volume, etc.)
                    extended_data = get_extended_market_info(tickers)
                    
                    sc = get_portfolio_analysis(client.to_dict(), market_summary, extended_data)
                    st.session_state['ai_analysis'] = sc
            
            if st.session_state.get('ai_analysis'):
                try:
                    # Parse JSON
                    analysis = json.loads(st.session_state['ai_analysis'])
                    
                    # --- Dashboard UI ---
                    # 1. Top Row: Score & Summary
                    col_score, col_sum = st.columns([1, 2])
                    with col_score:
                         score = analysis.get('health_score', 0)
                         st.metric("Portfolio Health Score", f"{score}/100")
                         st.progress(score / 100)
                    with col_sum:
                        st.markdown(f"**Executive Summary:**")
                        st.info(analysis.get('executive_summary', 'No summary provided.'))
                    
                    # 2. Key Insights Row
                    c1, c2, c3 = st.columns(3)
                    with c1:
                         st.write(f"**Risk Alignment:** {analysis.get('risk_alignment', 'Unknown')}")
                    with c2:
                        st.write(f"**Market Sentiment:** {analysis.get('market_sentiment', 'Unknown')}")
                    
                    # 3. Opportunities & Threats Cards
                    col_opp, col_thr = st.columns(2)
                    with col_opp:
                        st.success("🚀 Top Opportunities")
                        for item in analysis.get('top_opportunities', []):
                            st.markdown(f"**{item['ticker']}**: {item['reason']}")
                    
                    with col_thr:
                        st.error("⚠️ Top Threats")
                        for item in analysis.get('top_threats', []):
                            st.markdown(f"**{item['ticker']}**: {item['reason']}")

                    # 4. Action Plan
                    st.markdown("### ✅ Action Plan")
                    for step in analysis.get('action_plan', []):
                        st.markdown(f"- {step}")

                except json.JSONDecodeError:
                     # Fallback for old markdown responses or errors
                    st.markdown(st.session_state['ai_analysis'])
                except Exception as e:
                    st.error(f"Error rendering dashboard: {e}")
                    st.write(st.session_state['ai_analysis']) # Debug fallback
            else:
                st.info("Click 'Run X-Ray Scan' to generate insights.")

        # --- Tab 2: News Impact ---
        with tab_news:
            st.markdown("#### Real-time News Impact")
            col_n_btn, col_n_txt = st.columns([1,3])
            with col_n_btn:
                if st.button("Scan News"):
                    with st.spinner("Fetching global feeds..."):
                        tickers = list(portfolio.keys())
                        news_items = []
                        for t in tickers:
                            news_items.extend(get_market_news(t))
                        impact_analysis = analyze_news_impact(news_items[:5], portfolio, api_key=api_key)
                        st.session_state['news_impact'] = impact_analysis
            
            if st.session_state.get('news_impact'):
                st.warning(st.session_state['news_impact'], icon="⚠️")

        # --- Tab 3: Stress Test (Black Swan) ---
        with tab_sim:
            st.markdown("#### Scenario Simulation")
            st.caption("Test resilience against hypothetical market shocks.")
            
            scenario_input = st.selectbox("Select Scenario", [
                "Tech Sector Correction (-15%)", 
                "Interest Rate Spike (+200bps)", 
                "Global Recession",
                "Custom..."
            ])
            
            if scenario_input == "Custom...":
                scenario_input = st.text_input("Describe custom scenario")
            
            if st.button("Run Simulation"):
                 with st.spinner("Calculating VaR and drawdown..."):
                    sim_res = run_scenario_simulation(portfolio, scenario_input, client.to_dict(), api_key=api_key)
                    st.session_state['sim_result'] = sim_res
            
            if st.session_state.get('sim_result'):
                st.markdown(st.session_state['sim_result'])

        # --- Tab 4: Investment Committee (CrewAI) ---
        with tab_crew:
            st.markdown("####Autonomous Strategy Team")
            st.caption("Deploy a team of AI agents (Analyst, Risk Officer, Wealth Manager) to deliberate on this portfolio.")
            
            if st.button("Deploy Agent Crew", type="primary"):
                # Status Container for Real-time Feedback
                status_container = st.empty()
                def update_status_ui(msg):
                    status_container.info(f"🤖 {msg}")

                with st.spinner("Agents are deliberating..."):
                    tickers = list(portfolio.keys())
                    market_summary = get_market_data(tickers).to_string()
                    
                    results = run_crew_analysis(
                        client.to_dict(), 
                        portfolio, 
                        market_summary, 
                        api_key=api_key, 
                        status_callback=update_status_ui
                    )
                    st.session_state['crew_results'] = results
                    status_container.success("Strategy Session Adjourned!")
            
            if st.session_state.get('crew_results'):
                results = st.session_state['crew_results']
                
                exp_analyst = st.expander("📊 Market Analyst Report", expanded=True)
                with exp_analyst:
                    try:
                        d = json.loads(results.get("Market Analyst", "{}"))
                        c1, c2 = st.columns(2)
                        c1.markdown("**Opportunities**")
                        c1.dataframe(pd.DataFrame(d.get("opportunities", [])), hide_index=True)
                        c2.markdown("**Threats**")
                        c2.dataframe(pd.DataFrame(d.get("threats", [])), hide_index=True)
                    except:
                        st.write(results.get("Market Analyst"))

                exp_risk = st.expander("🛡️ Risk Officer Assessment", expanded=False)
                with exp_risk:
                     try:
                        d = json.loads(results.get("Risk Manager", "{}"))
                        st.metric("Risk Score (1-10)", d.get("risk_score"))
                        st.write(f"**Concerns:** {', '.join(d.get('concerns', []))}")
                     except:
                        st.write(results.get("Risk Manager"))

                exp_manager = st.expander("🎩 Wealth Manager Verdict", expanded=True)
                with exp_manager:
                    st.markdown(results.get("Wealth Manager"))

    # ---------------------------------------------------------
    # 2.5 Detailed Holdings (Full Width)
    # ---------------------------------------------------------
    st.markdown("###")
    st.markdown("### 📋 Portfolio Structure")
    st.dataframe(
        df_port[['Ticker', 'Name', 'Category', 'Price', 'Change', 'Allocation', 'Value']],
        column_config={
            "Ticker": st.column_config.TextColumn("Symbol", width="small"),
            "Name": st.column_config.TextColumn("Asset Name", width="medium"),
            "Category": st.column_config.TextColumn("Type", width="small"),
            "Price": st.column_config.NumberColumn("Live Price", format="$%.2f"),
            "Change": st.column_config.NumberColumn(
                "24h %", 
                format="%.2f%%", 
                help="Daily percentage change from NASDAQ/NYSE"
            ),
            "Allocation": st.column_config.ProgressColumn(
                "Weight %", 
                format="%.1f%%", 
                min_value=0, 
                max_value=100
            ),
            "Value": st.column_config.NumberColumn(
                "Market Value", 
                format="$%d",
                help="Current market value of the holding"
            )
        },
        use_container_width=True,
        hide_index=True,
        height=500  # Increased table size
    )

    # ---------------------------------------------------------
    # 3. Actions Footer
    # ---------------------------------------------------------
    st.markdown("---")
    col_act1, col_act2, col_act3 = st.columns(3)
    
    with col_act1:
        if st.button("📅 Draft Review Agenda"):
            with st.spinner("Drafting..."):
                agenda = generate_meeting_agenda(client.to_dict(), api_key=api_key)
                st.session_state['meeting_agenda'] = agenda
    
    with col_act2:
        if st.button("📄 Export PDF Report"):
            from fpdf import FPDF
            import tempfile
            # Quick PDF gen logic
            pdf = FPDF()
            pdf.add_page()
            pdf.set_font("Arial", size=12)
            pdf.cell(200, 10, txt=f"WealthPilot Report: {client.get('Surname', client.get('LastName'))}", ln=1, align='C')
            pdf.cell(200, 10, txt=f"Generated: {pd.Timestamp.now().strftime('%Y-%m-%d')}", ln=1, align='C')
            # Save to temp
            with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
                pdf.output(tmp.name)
                with open(tmp.name, "rb") as f:
                    st.download_button("Download File", f, file_name="Report.pdf")

    with col_act3:
        st.caption("Meeting agenda will appear here:")
        if st.session_state.get('meeting_agenda'):
            st.text_area("Agenda", st.session_state['meeting_agenda'], height=100)


elif page == "Market Intelligence":
    st.title("Market Intelligence")
    st.markdown("Real-time market tracking for wealth strategies.")
    
    # Ticker names mapping
    ticker_names = {
        "SPY": "S&P 500 ETF",
        "QQQ": "Nasdaq 100 ETF",
        "IWM": "Russell 2000 ETF",
        "GLD": "Gold ETF",
        "BND": "Bond ETF",
        "BTC-USD": "Bitcoin"
    }
    
    tickers = list(ticker_names.keys())
    data = get_market_data(tickers)
    
    if not data.empty:
        # Add full name column
        data['Name'] = data['Ticker'].map(ticker_names)
        data = data[['Ticker', 'Name', 'Price', 'Change', 'PctChange']]
        st.dataframe(data, use_container_width=True)
        
        # Price History Chart
        st.subheader("Price History")
        
        # Create selectbox options with full names
        ticker_options = [f"{t} - {ticker_names[t]}" for t in tickers]
        sel_option = st.selectbox("Select Ticker for Detail", ticker_options)
        sel_ticker = sel_option.split(" - ")[0]
        
        # Fetch history
        history = get_ticker_history(sel_ticker, period="1mo")
        
        if not history.empty:
            fig_history = px.line(history, x='Date', y='Close', title=f'{ticker_names[sel_ticker]} - 1 Month Price History')
            fig_history.update_layout(xaxis_title="Date", yaxis_title="Price (USD)")
            st.plotly_chart(fig_history, use_container_width=True)
            
            # Also show current price metric
            row = data[data['Ticker'] == sel_ticker].iloc[0]
            st.metric(ticker_names[sel_ticker], f"${row['Price']}", f"{row['PctChange']}%")
        else:
            st.warning(f"Unable to fetch history for {sel_ticker}")
    else:
        st.warning("Unable to fetch market data.")

elif page == "🤖 AI Chatbot":
    st.title("🤖 WealthBot - Your Personal Investment Guide")
    st.markdown("##### *Your 24/7 partner for financial clarity and portfolio growth.*")
    
    # Create two columns for layout
    col_main, col_sidebar = st.columns([2, 1])
    
    with col_sidebar:
        st.markdown("### 🛠️ Assistant Tools")
        
        # Quick action buttons in an expander
        with st.expander("🚀 Quick Actions", expanded=True):
            if st.button("💡 Explain a Concept", help("Get simple explanations for complex financial terms")):
                st.session_state['quick_action'] = 'explain'
            
            if st.button("📊 Portfolio Checkup", help("Analyze your current holdings and risk")):
                st.session_state['quick_action'] = 'portfolio'
            
            if st.button("📈 Market Outlook", help("Get the latest trends on specific stocks")):
                st.session_state['quick_action'] = 'market'
            
            if st.button("🔄 Start Over", type="secondary"):
                st.session_state['chat_history'] = []
                st.session_state['chatbot_context'] = None
                st.rerun()

        st.markdown("---")
        
        # Context selector with Demo option
        st.markdown("### 👤 Client Context")
        st.info("Select a client profile to give WealthBot awareness of your financial situation.")
        
        client_options = ["None", "🔵 Demo Client (Example)"]
        if not df_clients.empty:
            # Check if new data structure exists
            if 'FirstName' in df_clients.columns and 'LastName' in df_clients.columns:
                real_clients = df_clients['ClientId'].astype(str) + " - " + df_clients['FirstName'] + " " + df_clients['LastName']
            else:
                # Fallback to old structure
                real_clients = df_clients['CustomerId'].astype(str) + " - " + df_clients['Surname']
            client_options.extend(real_clients.tolist())
            
        selected_client = st.selectbox("Select Profile:", client_options)
        
        if selected_client == "🔵 Demo Client (Example)":
            # Dummy Data
            dummy_context = {
                "client_name": "Alex Taylor",
                "age": 42,
                "risk_profile": "Growth",
                "financial_goal": "Early Retirement",
                "occupation": "Software Architect",
                "net_worth": 1250000,
                "portfolio": {"AAPL": 50000, "VTI": 100000, "BND": 20000, "TSLA": 15000},
                "time_horizon": "15 years"
            }
            st.session_state['chatbot_context'] = dummy_context
            st.success(f"✅ Loaded Demo Profile: {dummy_context['client_name']}")
            
            # Pre-load dummy chat if empty
            if not st.session_state['chat_history']:
                 st.session_state['chat_history'] = [
                    {"role": "user", "content": "Hi WealthBot, can you check if my portfolio is aggressive enough for early retirement?"},
                    {"role": "bot", "content": f"Hello Alex! 👋\n\nI see you're aiming for **Early Retirement** with a **Growth** risk profile. Currently, your portfolio is heavily weighted towards Equities (AAPL, VTI, TSLA), which aligns well with a growth strategy.\n\nHowever, you have about 10% in Bonds (BND). For a 15-year horizon, this is a reasonable safety net, but if you want to maximize growth, you might consider diversifying into international markets or small-cap ETFs to boost potential returns.\n\nWould you like me to simulate a scenario where we increase your equity exposure?"}
                ]
            
            with st.expander("View Demo Details"):
                st.json(dummy_context)

        elif selected_client != "None":
            client_id = selected_client.split(" - ")[0]
            
            # Handle both old and new data structures
            if 'ClientId' in df_clients.columns:
                client_data = df_clients[df_clients['ClientId'] == client_id].iloc[0]
            else:
                client_data = df_clients[df_clients['CustomerId'] == client_id].iloc[0]
            
            # Build context
            context = {
                "client_name": f"{client_data.get('FirstName', '')} {client_data.get('LastName', client_data.get('Surname', ''))}",
                "age": client_data.get('Age'),
                "risk_profile": client_data.get('RiskProfile'),
                "financial_goal": client_data.get('FinancialGoal'),
                "portfolio": json.loads(client_data['Portfolio']) if isinstance(client_data['Portfolio'], str) else client_data['Portfolio']
            }
            
            # Add new fields if available
            if 'Occupation' in client_data:
                context['occupation'] = client_data['Occupation']
            if 'NetWorth' in client_data:
                context['net_worth'] = client_data['NetWorth']
            if 'TimeHorizon' in client_data:
                context['time_horizon'] = client_data['TimeHorizon']
            
            st.session_state['chatbot_context'] = context
            st.success(f"✅ Context set for {context['client_name']}")
            
            with st.expander("View Context"):
                st.json(context)
    
    with col_main:
        # Chat Interface
        st.markdown("### 💬 Conversation")
        
        # Use a container for the chat history
        chat_container = st.container()
        
        with chat_container:
            if not st.session_state['chat_history']:
                st.markdown(
                    """
                    <div style="background-color: #f0f2f6; padding: 20px; border-radius: 10px; margin-bottom: 20px;">
                        <h4>👋 Welcome to WealthPilot AI!</h4>
                        <p>I'm here to help you navigate the financial markets. You can ask me to:</p>
                        <ul>
                            <li>Analyze your current portfolio risk.</li>
                            <li>Explain complex financial jargon.</li>
                            <li>Suggest investment strategies based on your goals.</li>
                        </ul>
                        <p><i>Try selecting "Demo Client" in the sidebar to see an example!</i></p>
                    </div>
                    """, 
                    unsafe_allow_html=True
                )
            
            # Display chat messages
            for msg in st.session_state['chat_history']:
                role = msg['role']
                if role == 'user':
                    with st.chat_message("user", avatar="👤"):
                        st.markdown(msg['content'])
                else:
                    with st.chat_message("assistant", avatar="🤖"):
                        st.markdown(msg['content'])
        
        # Handle quick actions logic (inputs)
        if 'quick_action' in st.session_state:
            action = st.session_state['quick_action']
            with st.container(): # Group inputs
                st.markdown("---")
                if action == 'explain':
                    st.info("🔍 **Explainer Mode Active**")
                    concept = st.text_input("What term or concept explains?", placeholder="e.g. 'Short Selling', 'Beta', 'ETF'")
                    if st.button("Explain This") and concept:
                        with st.spinner("Consulting financial knowledge base..."):
                            response = explain_financial_concept(concept, api_key=api_key)
                            st.session_state['chat_history'].append({"role": "user", "content": f"Explain: {concept}"})
                            st.session_state['chat_history'].append({"role": "bot", "content": response})
                            del st.session_state['quick_action']
                            st.rerun()
                
                elif action == 'portfolio':
                    if st.session_state['chatbot_context']:
                        st.info("📊 **Portfolio Analysis Mode Active**")
                        if st.button("Run Comprehensive Analysis"):
                            with st.spinner("Analyzing portfolio allocation, risk, and goals..."):
                                context = st.session_state['chatbot_context']
                                response = get_portfolio_suggestions(
                                    context['portfolio'],
                                    context['risk_profile'],
                                    context['financial_goal'],
                                    api_key=api_key
                                )
                                st.session_state['chat_history'].append({"role": "user", "content": "Please analyze my portfolio health."})
                                st.session_state['chat_history'].append({"role": "bot", "content": response})
                                del st.session_state['quick_action']
                                st.rerun()
                    else:
                        st.warning("⚠️ Please select a client profile (or Demo Client) from the sidebar first.")
                        if st.button("Cancel Action"):
                            del st.session_state['quick_action']
                            st.rerun()
                
                elif action == 'market':
                    st.info("📈 **Market Scout Mode Active**")
                    ticker = st.text_input("Which stock are you interested in?", placeholder="e.g. NVDA, TSLA")
                    if st.button("Scout Market") and ticker:
                        with st.spinner(f"Gathering intelligence on {ticker}..."):
                            query = f"What is the current market sentiment and outlook for {ticker}?"
                            response = chat_with_bot(query, api_key=api_key)
                            st.session_state['chat_history'].append({"role": "user", "content": f"What's the outlook for {ticker}?"})
                            st.session_state['chat_history'].append({"role": "bot", "content": response})
                            del st.session_state['quick_action']
                            st.rerun()
        
        # Main Chat Input
        if 'chat_input' not in st.session_state:
            st.session_state.chat_input = ""
            
        # Use native chat input if available (Streamlit > 1.24)
        if prompt := st.chat_input("Ask WealthBot anything..."):
            # Add user message immediately
            st.session_state['chat_history'].append({"role": "user", "content": prompt})
            
            # Force a rerun to show user message immediately? 
            # Actually st.chat_message handles this well without rerun usually, but we are appending to state.
            
            with st.chat_message("user", avatar="👤"):
                st.markdown(prompt)
            
            with st.chat_message("assistant", avatar="🤖"):
                with st.spinner("Thinking..."):
                    response = chat_with_bot(
                        prompt,
                        chat_history=st.session_state['chat_history'][:-1], # Exclude just added
                        context=st.session_state['chatbot_context'],
                        api_key=api_key
                    )
                    st.markdown(response)
            
            # Appenda assistant response
            st.session_state['chat_history'].append({"role": "bot", "content": response})
        
        # Sample questions footer
        if not st.session_state['chat_history']:
            st.markdown("---")
            st.caption("Try asking:")
            cols = st.columns(3)
            with cols[0]:
                st.button("🤔 Explain Value vs Growth", on_click=lambda: st.session_state['chat_history'].append({"role": "user", "content": "Explain Value vs Growth"}) or st.rerun())
            with cols[1]:
                st.button("🛡️ How to hedge risk?", on_click=lambda: st.session_state['chat_history'].append({"role": "user", "content": "How can I hedge my portfolio risk?"}) or st.rerun())
            with cols[2]:
                st.button("🔮 Future of Tech stocks", on_click=lambda: st.session_state['chat_history'].append({"role": "user", "content": "What is the future outlook for Tech stocks?"}) or st.rerun())

>>>>>>> parent of 37a5995 (Commit)
=======
import streamlit as st
import pandas as pd
import json
import os
import plotly.express as px
from utils.market_data import get_market_data, get_market_news, get_ticker_history, get_ticker_info, get_extended_market_info
from utils.ai_agent import configure_genai, get_portfolio_analysis, chat_with_agent, analyze_news_impact, generate_meeting_agenda, run_scenario_simulation
from utils.crew_agent import run_crew_analysis
from utils.chatbot_agent import chat_with_bot, get_investment_advice, explain_financial_concept, get_portfolio_suggestions
from dotenv import load_dotenv

# Load environment variables
load_dotenv()


# Page Config
st.set_page_config(page_title="WealthPilot | Accenture", layout="wide", page_icon="📈")

# Define the dialog function (must be at module level or before use)
# Define the dialog function (must be at module level or before use)
@st.dialog("💬 AI Client Assistant", width="large") 
def open_ai_assistant(client_data, portfolio_data, api_key):
    # Setup styles for the modal
    st.markdown("""
        <style>
        div[data-testid="stDialog"] div[role="dialog"] {
            width: 80vw; /* Attempt to make it wider via CSS fallback */
        }
        </style>
    """, unsafe_allow_html=True)

    # Initialize chat history
    if "popup_chat_history" not in st.session_state:
        st.session_state.popup_chat_history = []
        # Concise greeting
        st.session_state.popup_chat_history.append({
            "role": "model", 
            "content": "Hello! I'm ready to assist with this portfolio. click a suggestion below or type your question."
        })

    # --- Suggested Questions (Real-Time Scenarios) ---
    st.markdown("##### � Quick Actions: Real-Time Scenarios")
    
    # Helper to handle button click
    def ask_question(q):
        st.session_state.popup_chat_history.append({"role": "user", "content": q})
        st.session_state['trigger_response'] = q
    
    # 2 rows of 3 buttons
    r1c1, r1c2, r1c3 = st.columns(3)
    with r1c1:
        if st.button("📰 Audit News Impact", use_container_width=True, help="Check for negative news on top holdings today", key="btn_news_audit"):
             ask_question("Scan for any negative news or controversies regarding the top 3 holdings in this portfolio today. How should we react?")
             st.rerun()
    with r1c2:
        if st.button("📉 Market Drop Simulation", use_container_width=True, help="Simulate a 5% market drop", key="btn_drop_sim"):
             ask_question("If the S&P 500 drops 5% today, which assets in this portfolio will likely suffer the most? Estimate the impact.")
             st.rerun()
    with r1c3:
        if st.button("⚖️ Check Risk Drift", use_container_width=True, help="Is the portfolio too risky?", key="btn_risk_drift"):
             ask_question("Analyze if the current asset allocation has drifted from the client's 'Moderate' risk profile. Are we over-exposed to Tech?")
             st.rerun()
             
    r2c1, r2c2, r2c3 = st.columns(3)
    with r2c1:
        if st.button("🗓️ Pre-Meeting Brief", use_container_width=True, help="Prepare for a client call", key="btn_meet_prep"):
             ask_question("I have a call with this client in 10 mins. Give me a 3-point agenda focusing on their recent performance and a new investment idea.")
             st.rerun()
    with r2c2:
        if st.button("💸 Tax Loss Harvesting", use_container_width=True, help="Look for tax efficiency", key="btn_tax_loss"):
             ask_question("Identify potential candidates for tax-loss harvesting in this portfolio based on typical market performance (assume current prices).")
             st.rerun()
    with r2c3:
        if st.button("🔎 Competitor Analysis", use_container_width=True, help("Compare top holding to peers", key="btn_comp_anal")):
             ask_question("Take the largest single stock holding here and compare its recent performance against its top 2 competitors.")
             st.rerun()

    st.markdown("---")

    # Display chat messages (Scrollable container usually handled by Streamlit automatically)
    for msg in st.session_state.popup_chat_history:
        role = msg["role"]
        display_role = "assistant" if role == "model" or role == "bot" else "user"
        with st.chat_message(display_role):
            st.write(msg["content"])

    # Handle Triggered Response (from Buttons)
    if st.session_state.get('trigger_response'):
        prompt = st.session_state['trigger_response']
        del st.session_state['trigger_response'] # Clear trigger
        
        # Don't show user message again if it's already in history (which we did above)
        # But we need to generate response
        with st.chat_message("assistant"):
            with st.spinner("Analyzing context..."):
                context_str = f"""
                You are a sophisticated AI Wealth Assistant.
                **Current Focus:**
                Client: {client_data}
                Portfolio: {portfolio_data}
                **User Persona:** Wealth Manager.
                **Goal:** detailed, accurate, safe financial insights.
                """
                from utils.ai_agent import chat_with_agent
                response = chat_with_agent(prompt, context_str)
                st.write(response)
                st.session_state.popup_chat_history.append({"role": "model", "content": response})


    # Chat Input (Bottom)
    if prompt := st.chat_input("Ask about this client's portfolio..."):
        st.session_state.popup_chat_history.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.write(prompt)
            
        with st.chat_message("assistant"):
            with st.spinner("Analyzing context..."):
                # Construct focused context
                context_str = f"""
                You are a sophisticated AI Wealth Assistant.
                
                **Current Focus:**
                Client: {client_data}
                Portfolio: {portfolio_data}
                
                **User Persona:**
                The user is a Wealth Manager asking about this client, OR asking to simulate a response for the client.
                
                **Goal:**
                Provide detailed, accurate, and safe financial insights based on the provided portfolio.
                Address concerns about market analysis and client specifics.
                """
                
                from utils.ai_agent import chat_with_agent
                
                response = chat_with_agent(prompt, context_str)
                st.write(response)
                st.session_state.popup_chat_history.append({"role": "model", "content": response})
    
    # Footer tools
    col_clear, col_close = st.columns([1, 4])
    with col_clear:
        if st.button("🧹 Clear", help("Clear chat history")):
            st.session_state.popup_chat_history = []
            st.rerun()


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

if page == "Dashboard":
    st.title("Wealth Manager Dashboard")
    
    # Determine which data structure we're using
    is_new_structure = 'NetWorth' in df_clients.columns
    balance_col = 'NetWorth' if is_new_structure else 'Balance'
    id_col = 'ClientId' if is_new_structure else 'CustomerId'
    name_col = 'LastName' if is_new_structure else 'Surname'
    
    # Top Metrics
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("Total Clients", len(df_clients))
    with col2:
        total_aum = df_clients[balance_col].sum()
        st.metric("Total AUM", f"${total_aum:,.0f}")
    with col3:
        # Calculate average risk score
        risk_dist = df_clients['RiskProfile'].value_counts()
        avg_risk = "Balanced"  # Default
        if 'Moderate' in risk_dist.index:
            avg_risk = "Moderate"
        st.metric("Avg Risk Profile", avg_risk)
    with col4:
        if 'CreditScore' in df_clients.columns:
            churn_risk = df_clients[df_clients['CreditScore'] < 600].shape[0]
            st.metric("Low Credit Clients", churn_risk, delta_color="inverse")
        else:
            st.metric("Active Clients", df_clients['IsActiveMember'].sum() if 'IsActiveMember' in df_clients.columns else len(df_clients))

    st.markdown("### Client Overview")
    
    # Filter
    filter_risk = st.multiselect("Filter by Risk Profile", df_clients['RiskProfile'].unique())
    if filter_risk:
        filtered_df = df_clients[df_clients['RiskProfile'].isin(filter_risk)]
    else:
        filtered_df = df_clients
    
    # Display appropriate columns based on data structure
    if is_new_structure:
        display_cols = [id_col, 'FirstName', name_col, 'Age', 'Occupation', balance_col, 'RiskProfile', 'FinancialGoal']
        display_df = filtered_df[display_cols].copy()
        display_df = display_df.rename(columns={balance_col: 'Net Worth'})
    else:
        display_cols = [id_col, name_col, 'Age', balance_col, 'RiskProfile', 'FinancialGoal']
        display_df = filtered_df[display_cols].copy()
        display_df = display_df.rename(columns={balance_col: 'Balance'})
    
    st.dataframe(display_df, use_container_width=True)
    
    # Charts
    c1, c2 = st.columns(2)
    with c1:
        fig_risk = px.pie(df_clients, names='RiskProfile', title='Client Risk Distribution', hole=0.4)
        st.plotly_chart(fig_risk, use_container_width=True)
    with c2:
        # Geography chart - handle both structures
        if 'Location' in df_clients.columns:
            # Extract state from location for new structure
            df_clients['State'] = df_clients['Location'].str.split(',').str[-1].str.strip()
            fig_geo = px.bar(df_clients, x='State', y=balance_col, title='AUM by State')
        elif 'Geography' in df_clients.columns:
            fig_geo = px.bar(df_clients, x='Geography', y=balance_col, title='AUM by Geography')
        else:
            # Fallback: show by risk profile
            fig_geo = px.bar(df_clients, x='RiskProfile', y=balance_col, title='AUM by Risk Profile')
        st.plotly_chart(fig_geo, use_container_width=True)
elif page == "Client View":
    st.title("💼 Client Portfolio Command Center")
    st.markdown("##### *Strategic oversight and decision support system.*")
    st.markdown("---")

    # Determine data structure
    is_new_structure = 'ClientId' in df_clients.columns
    id_col = 'ClientId' if is_new_structure else 'CustomerId'
    
    # Client Selection Wrapper
    with st.container():
        # Layout: Selector (Left/Middle) | Spacer | Button (Far Right)
        col_sel, col_space, col_btn = st.columns([2, 2, 1])
        
        with col_sel:
            if is_new_structure:
                client_options = df_clients[id_col].astype(str) + " - " + df_clients['FirstName'] + " " + df_clients['LastName']
            else:
                client_options = df_clients[id_col].astype(str) + " - " + df_clients['Surname']
            
            client_id = st.selectbox("Select Client Account", client_options)
            selected_id = client_id.split(" - ")[0]
            
            # Ensure safe comparison by casting ID column to string
            client = df_clients[df_clients[id_col].astype(str) == selected_id].iloc[0]

        with col_btn:
            # Floating Action Button / Pop-up Trigger - Aligned to bottom of column to match selectbox
            st.write("") 
            st.write("") 
            if st.button("💬 Open AI Assistant", key="btn_ai_assist", help="Open AI Assistant", type="primary", use_container_width=True):
                 open_ai_assistant(client.to_dict(), json.loads(client['Portfolio']), api_key)

    # ---------------------------------------------------------
    # 1. High-Level Metrics Dashboard
    # ---------------------------------------------------------
    
    # Calculate some derived metrics for display
    portfolio = json.loads(client['Portfolio'])
    total_value = sum(portfolio.values())
    cash_est = total_value * 0.05 # Simulate 5% cash position for demo
    equity_est = total_value * 0.95
    
    m1, m2, m3, m4 = st.columns(4)
    with m1:
        st.metric("Total Assets (AUM)", f"${total_value:,.0f}", delta="+2.4% (MTD)")
    with m2:
        st.metric("Risk Profile", client['RiskProfile'], delta="Aligned")
    with m3:
        st.metric("Cash Position (Est.)", f"${cash_est:,.0f}", delta="-1.2%")
    with m4:
        st.metric("Financial Goal", client['FinancialGoal'][:15]+"...")

    st.markdown("###") # Spacer

    # ---------------------------------------------------------
    # 2. Main Workspace Layout
    # ---------------------------------------------------------
    col_left, col_right = st.columns([1, 2])

    # LEFT COLUMN: Client Snapshot & Holdings
    with col_left:
        with st.expander("👤 Client Profile Card", expanded=True):
            if is_new_structure:
                st.write(f"**Name:** {client['FirstName']} {client['LastName']}")
                st.write(f"**Age:** {client['Age']} | **State:** {client.get('Location', 'Unknown').split(',')[-1]}")
                st.write(f"**Occupation:** {client['Occupation']}")
                st.write(f"**Email:** {client['Email']}")
                st.write(f"**Phone:** {client['Phone']}")
            else:
                st.write(f"**Surname:** {client['Surname']}")
                st.write(f"**Credit Score:** {client['CreditScore']}")
            
            st.info(f"**Notes:** Long-term relationship. Prefers weekly updates.")

        st.subheader("📊 Asset Allocation")
        
        # Enrich Data for Table/Chart
        p_data = []
        
        # Fetch Real-Time Data (Batch)
        rt_tickers = list(portfolio.keys())
        rt_data = get_market_data(rt_tickers)
        
        for ticker, amount in portfolio.items():
            info = get_ticker_info(ticker)
            
            # Get real-time stats if available
            current_price = 0.0
            day_change = 0.0
            if not rt_data.empty and ticker in rt_data['Ticker'].values:
                row = rt_data[rt_data['Ticker'] == ticker].iloc[0]
                current_price = row['Price']
                day_change = row['PctChange']
            
            p_data.append({
                "Ticker": ticker,
                "Name": info['Name'],
                "Category": info['Category'],
                "Allocation": (amount/total_value)*100,
                "Value": amount,
                "Price": current_price,
                "Change": day_change
            })
        df_port = pd.DataFrame(p_data)

        # Donut Chart
        fig = px.pie(df_port, values='Value', names='Category', hole=0.6, color_discrete_sequence=px.colors.qualitative.Prism)
        fig.update_layout(showlegend=False, margin=dict(t=0, b=0, l=0, r=0), height=200)
        # Add text in center
        fig.add_annotation(text=f"{len(portfolio)}<br>Assets", showarrow=False, font_size=14)
        st.plotly_chart(fig, use_container_width=True)



    # RIGHT COLUMN: Strategy & Intelligence
    with col_right:
        st.subheader("🧠 Strategic Planning Engine")
        
        # Tabs for different Manager Actions
        tab_intel, tab_news, tab_sim, tab_crew = st.tabs([
            "🔍 Portfolio X-Ray", 
            "📰 Market Impact", 
            "⚠️ Stress Test", 
            "🧙‍♂️ Investment Committee"
        ])

        # --- Tab 1: AI Analysis (Portfolio X-Ray) ---
        with tab_intel:
            st.markdown("#### AI Health Check")
            st.caption("Generate an instant analysis of the portfolio against the client's goals.")
            
            if st.button("Run X-Ray Scan", type="primary"):
                with st.spinner("Analyzing diversification"):
                    tickers = list(portfolio.keys())
                    # 1. Basic Market Snapshot
                    market_summary = get_market_data(tickers).to_string()
                    # 2. Deep Dive Data (52wk, Volume, etc.)
                    extended_data = get_extended_market_info(tickers)
                    
                    sc = get_portfolio_analysis(client.to_dict(), market_summary, extended_data)
                    st.session_state['ai_analysis'] = sc
            
            if st.session_state.get('ai_analysis'):
                try:
                    # Parse JSON
                    analysis = json.loads(st.session_state['ai_analysis'])
                    
                    # --- Dashboard UI ---
                    # 1. Top Row: Score & Summary
                    col_score, col_sum = st.columns([1, 2])
                    with col_score:
                         score = analysis.get('health_score', 0)
                         st.metric("Portfolio Health Score", f"{score}/100")
                         st.progress(score / 100)
                    with col_sum:
                        st.markdown(f"**Executive Summary:**")
                        st.info(analysis.get('executive_summary', 'No summary provided.'))
                    
                    # 2. Key Insights Row
                    c1, c2, c3 = st.columns(3)
                    with c1:
                         st.write(f"**Risk Alignment:** {analysis.get('risk_alignment', 'Unknown')}")
                    with c2:
                        st.write(f"**Market Sentiment:** {analysis.get('market_sentiment', 'Unknown')}")
                    
                    # 3. Opportunities & Threats Cards
                    col_opp, col_thr = st.columns(2)
                    with col_opp:
                        st.success("🚀 Top Opportunities")
                        for item in analysis.get('top_opportunities', []):
                            st.markdown(f"**{item['ticker']}**: {item['reason']}")
                    
                    with col_thr:
                        st.error("⚠️ Top Threats")
                        for item in analysis.get('top_threats', []):
                            st.markdown(f"**{item['ticker']}**: {item['reason']}")

                    # 4. Action Plan
                    st.markdown("### ✅ Action Plan")
                    for step in analysis.get('action_plan', []):
                        st.markdown(f"- {step}")

                except json.JSONDecodeError:
                     # Fallback for old markdown responses or errors
                    st.markdown(st.session_state['ai_analysis'])
                except Exception as e:
                    st.error(f"Error rendering dashboard: {e}")
                    st.write(st.session_state['ai_analysis']) # Debug fallback
            else:
                st.info("Click 'Run X-Ray Scan' to generate insights.")

        # --- Tab 2: News Impact ---
        with tab_news:
            st.markdown("#### Real-time News Impact")
            col_n_btn, col_n_txt = st.columns([1,3])
            with col_n_btn:
                if st.button("Scan News"):
                    with st.spinner("Fetching global feeds..."):
                        tickers = list(portfolio.keys())
                        news_items = []
                        for t in tickers:
                            news_items.extend(get_market_news(t))
                        impact_analysis = analyze_news_impact(news_items[:5], portfolio, api_key=api_key)
                        st.session_state['news_impact'] = impact_analysis
            
            if st.session_state.get('news_impact'):
                st.warning(st.session_state['news_impact'], icon="⚠️")

        # --- Tab 3: Stress Test (Black Swan) ---
        with tab_sim:
            st.markdown("#### Scenario Simulation")
            st.caption("Test resilience against hypothetical market shocks.")
            
            scenario_input = st.selectbox("Select Scenario", [
                "Tech Sector Correction (-15%)", 
                "Interest Rate Spike (+200bps)", 
                "Global Recession",
                "Custom..."
            ])
            
            if scenario_input == "Custom...":
                scenario_input = st.text_input("Describe custom scenario")
            
            if st.button("Run Simulation"):
                 with st.spinner("Calculating VaR and drawdown..."):
                    sim_res = run_scenario_simulation(portfolio, scenario_input, client.to_dict(), api_key=api_key)
                    st.session_state['sim_result'] = sim_res
            
            if st.session_state.get('sim_result'):
                st.markdown(st.session_state['sim_result'])

        # --- Tab 4: Investment Committee (CrewAI) ---
        with tab_crew:
            st.markdown("####Autonomous Strategy Team")
            st.caption("Deploy a team of AI agents (Analyst, Risk Officer, Wealth Manager) to deliberate on this portfolio.")
            
            if st.button("Deploy Agent Crew", type="primary"):
                # Status Container for Real-time Feedback
                status_container = st.empty()
                def update_status_ui(msg):
                    status_container.info(f"🤖 {msg}")

                with st.spinner("Agents are deliberating..."):
                    tickers = list(portfolio.keys())
                    market_summary = get_market_data(tickers).to_string()
                    
                    results = run_crew_analysis(
                        client.to_dict(), 
                        portfolio, 
                        market_summary, 
                        api_key=api_key, 
                        status_callback=update_status_ui
                    )
                    st.session_state['crew_results'] = results
                    status_container.success("Strategy Session Adjourned!")
            
            if st.session_state.get('crew_results'):
                results = st.session_state['crew_results']
                
                exp_analyst = st.expander("📊 Market Analyst Report", expanded=True)
                with exp_analyst:
                    try:
                        d = json.loads(results.get("Market Analyst", "{}"))
                        c1, c2 = st.columns(2)
                        c1.markdown("**Opportunities**")
                        c1.dataframe(pd.DataFrame(d.get("opportunities", [])), hide_index=True)
                        c2.markdown("**Threats**")
                        c2.dataframe(pd.DataFrame(d.get("threats", [])), hide_index=True)
                    except:
                        st.write(results.get("Market Analyst"))

                exp_risk = st.expander("🛡️ Risk Officer Assessment", expanded=False)
                with exp_risk:
                     try:
                        d = json.loads(results.get("Risk Manager", "{}"))
                        st.metric("Risk Score (1-10)", d.get("risk_score"))
                        st.write(f"**Concerns:** {', '.join(d.get('concerns', []))}")
                     except:
                        st.write(results.get("Risk Manager"))

                exp_manager = st.expander("🎩 Wealth Manager Verdict", expanded=True)
                with exp_manager:
                    st.markdown(results.get("Wealth Manager"))

    # ---------------------------------------------------------
    # 2.5 Detailed Holdings (Full Width)
    # ---------------------------------------------------------
    st.markdown("###")
    st.markdown("### 📋 Portfolio Structure")
    st.dataframe(
        df_port[['Ticker', 'Name', 'Category', 'Price', 'Change', 'Allocation', 'Value']],
        column_config={
            "Ticker": st.column_config.TextColumn("Symbol", width="small"),
            "Name": st.column_config.TextColumn("Asset Name", width="medium"),
            "Category": st.column_config.TextColumn("Type", width="small"),
            "Price": st.column_config.NumberColumn("Live Price", format="$%.2f"),
            "Change": st.column_config.NumberColumn(
                "24h %", 
                format="%.2f%%", 
                help="Daily percentage change from NASDAQ/NYSE"
            ),
            "Allocation": st.column_config.ProgressColumn(
                "Weight %", 
                format="%.1f%%", 
                min_value=0, 
                max_value=100
            ),
            "Value": st.column_config.NumberColumn(
                "Market Value", 
                format="$%d",
                help="Current market value of the holding"
            )
        },
        use_container_width=True,
        hide_index=True,
        height=500  # Increased table size
    )

    # ---------------------------------------------------------
    # 3. Actions Footer
    # ---------------------------------------------------------
    st.markdown("---")
    col_act1, col_act2, col_act3 = st.columns(3)
    
    with col_act1:
        if st.button("📅 Draft Review Agenda"):
            with st.spinner("Drafting..."):
                agenda = generate_meeting_agenda(client.to_dict(), api_key=api_key)
                st.session_state['meeting_agenda'] = agenda
    
    with col_act2:
        if st.button("📄 Export PDF Report"):
            from fpdf import FPDF
            import tempfile
            # Quick PDF gen logic
            pdf = FPDF()
            pdf.add_page()
            pdf.set_font("Arial", size=12)
            pdf.cell(200, 10, txt=f"WealthPilot Report: {client.get('Surname', client.get('LastName'))}", ln=1, align='C')
            pdf.cell(200, 10, txt=f"Generated: {pd.Timestamp.now().strftime('%Y-%m-%d')}", ln=1, align='C')
            # Save to temp
            with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
                pdf.output(tmp.name)
                with open(tmp.name, "rb") as f:
                    st.download_button("Download File", f, file_name="Report.pdf")

    with col_act3:
        st.caption("Meeting agenda will appear here:")
        if st.session_state.get('meeting_agenda'):
            st.text_area("Agenda", st.session_state['meeting_agenda'], height=100)


elif page == "Market Intelligence":
    st.title("Market Intelligence")
    st.markdown("Real-time market tracking for wealth strategies.")
    
    # Ticker names mapping
    ticker_names = {
        "SPY": "S&P 500 ETF",
        "QQQ": "Nasdaq 100 ETF",
        "IWM": "Russell 2000 ETF",
        "GLD": "Gold ETF",
        "BND": "Bond ETF",
        "BTC-USD": "Bitcoin"
    }
    
    tickers = list(ticker_names.keys())
    data = get_market_data(tickers)
    
    if not data.empty:
        # Add full name column
        data['Name'] = data['Ticker'].map(ticker_names)
        data = data[['Ticker', 'Name', 'Price', 'Change', 'PctChange']]
        st.dataframe(data, use_container_width=True)
        
        # Price History Chart
        st.subheader("Price History")
        
        # Create selectbox options with full names
        ticker_options = [f"{t} - {ticker_names[t]}" for t in tickers]
        sel_option = st.selectbox("Select Ticker for Detail", ticker_options)
        sel_ticker = sel_option.split(" - ")[0]
        
        # Fetch history
        history = get_ticker_history(sel_ticker, period="1mo")
        
        if not history.empty:
            fig_history = px.line(history, x='Date', y='Close', title=f'{ticker_names[sel_ticker]} - 1 Month Price History')
            fig_history.update_layout(xaxis_title="Date", yaxis_title="Price (USD)")
            st.plotly_chart(fig_history, use_container_width=True)
            
            # Also show current price metric
            row = data[data['Ticker'] == sel_ticker].iloc[0]
            st.metric(ticker_names[sel_ticker], f"${row['Price']}", f"{row['PctChange']}%")
        else:
            st.warning(f"Unable to fetch history for {sel_ticker}")
    else:
        st.warning("Unable to fetch market data.")

elif page == "🤖 AI Chatbot":
    st.title("🤖 WealthBot - Your Personal Investment Guide")
    st.markdown("##### *Your 24/7 partner for financial clarity and portfolio growth.*")
    
    # Create two columns for layout
    col_main, col_sidebar = st.columns([2, 1])
    
    with col_sidebar:
        st.markdown("### 🛠️ Assistant Tools")
        
        # Quick action buttons in an expander
        with st.expander("🚀 Quick Actions", expanded=True):
            if st.button("💡 Explain a Concept", help("Get simple explanations for complex financial terms")):
                st.session_state['quick_action'] = 'explain'
            
            if st.button("📊 Portfolio Checkup", help("Analyze your current holdings and risk")):
                st.session_state['quick_action'] = 'portfolio'
            
            if st.button("📈 Market Outlook", help("Get the latest trends on specific stocks")):
                st.session_state['quick_action'] = 'market'
            
            if st.button("🔄 Start Over", type="secondary"):
                st.session_state['chat_history'] = []
                st.session_state['chatbot_context'] = None
                st.rerun()

        st.markdown("---")
        
        # Context selector with Demo option
        st.markdown("### 👤 Client Context")
        st.info("Select a client profile to give WealthBot awareness of your financial situation.")
        
        client_options = ["None", "🔵 Demo Client (Example)"]
        if not df_clients.empty:
            # Check if new data structure exists
            if 'FirstName' in df_clients.columns and 'LastName' in df_clients.columns:
                real_clients = df_clients['ClientId'].astype(str) + " - " + df_clients['FirstName'] + " " + df_clients['LastName']
            else:
                # Fallback to old structure
                real_clients = df_clients['CustomerId'].astype(str) + " - " + df_clients['Surname']
            client_options.extend(real_clients.tolist())
            
        selected_client = st.selectbox("Select Profile:", client_options)
        
        if selected_client == "🔵 Demo Client (Example)":
            # Dummy Data
            dummy_context = {
                "client_name": "Alex Taylor",
                "age": 42,
                "risk_profile": "Growth",
                "financial_goal": "Early Retirement",
                "occupation": "Software Architect",
                "net_worth": 1250000,
                "portfolio": {"AAPL": 50000, "VTI": 100000, "BND": 20000, "TSLA": 15000},
                "time_horizon": "15 years"
            }
            st.session_state['chatbot_context'] = dummy_context
            st.success(f"✅ Loaded Demo Profile: {dummy_context['client_name']}")
            
            # Pre-load dummy chat if empty
            if not st.session_state['chat_history']:
                 st.session_state['chat_history'] = [
                    {"role": "user", "content": "Hi WealthBot, can you check if my portfolio is aggressive enough for early retirement?"},
                    {"role": "bot", "content": f"Hello Alex! 👋\n\nI see you're aiming for **Early Retirement** with a **Growth** risk profile. Currently, your portfolio is heavily weighted towards Equities (AAPL, VTI, TSLA), which aligns well with a growth strategy.\n\nHowever, you have about 10% in Bonds (BND). For a 15-year horizon, this is a reasonable safety net, but if you want to maximize growth, you might consider diversifying into international markets or small-cap ETFs to boost potential returns.\n\nWould you like me to simulate a scenario where we increase your equity exposure?"}
                ]
            
            with st.expander("View Demo Details"):
                st.json(dummy_context)

        elif selected_client != "None":
            client_id = selected_client.split(" - ")[0]
            
            # Handle both old and new data structures
            if 'ClientId' in df_clients.columns:
                client_data = df_clients[df_clients['ClientId'] == client_id].iloc[0]
            else:
                client_data = df_clients[df_clients['CustomerId'] == client_id].iloc[0]
            
            # Build context
            context = {
                "client_name": f"{client_data.get('FirstName', '')} {client_data.get('LastName', client_data.get('Surname', ''))}",
                "age": client_data.get('Age'),
                "risk_profile": client_data.get('RiskProfile'),
                "financial_goal": client_data.get('FinancialGoal'),
                "portfolio": json.loads(client_data['Portfolio']) if isinstance(client_data['Portfolio'], str) else client_data['Portfolio']
            }
            
            # Add new fields if available
            if 'Occupation' in client_data:
                context['occupation'] = client_data['Occupation']
            if 'NetWorth' in client_data:
                context['net_worth'] = client_data['NetWorth']
            if 'TimeHorizon' in client_data:
                context['time_horizon'] = client_data['TimeHorizon']
            
            st.session_state['chatbot_context'] = context
            st.success(f"✅ Context set for {context['client_name']}")
            
            with st.expander("View Context"):
                st.json(context)
    
    with col_main:
        # Chat Interface
        st.markdown("### 💬 Conversation")
        
        # Use a container for the chat history
        chat_container = st.container()
        
        with chat_container:
            if not st.session_state['chat_history']:
                st.markdown(
                    """
                    <div style="background-color: #f0f2f6; padding: 20px; border-radius: 10px; margin-bottom: 20px;">
                        <h4>👋 Welcome to WealthPilot AI!</h4>
                        <p>I'm here to help you navigate the financial markets. You can ask me to:</p>
                        <ul>
                            <li>Analyze your current portfolio risk.</li>
                            <li>Explain complex financial jargon.</li>
                            <li>Suggest investment strategies based on your goals.</li>
                        </ul>
                        <p><i>Try selecting "Demo Client" in the sidebar to see an example!</i></p>
                    </div>
                    """, 
                    unsafe_allow_html=True
                )
            
            # Display chat messages
            for msg in st.session_state['chat_history']:
                role = msg['role']
                if role == 'user':
                    with st.chat_message("user", avatar="👤"):
                        st.markdown(msg['content'])
                else:
                    with st.chat_message("assistant", avatar="🤖"):
                        st.markdown(msg['content'])
        
        # Handle quick actions logic (inputs)
        if 'quick_action' in st.session_state:
            action = st.session_state['quick_action']
            with st.container(): # Group inputs
                st.markdown("---")
                if action == 'explain':
                    st.info("🔍 **Explainer Mode Active**")
                    concept = st.text_input("What term or concept explains?", placeholder="e.g. 'Short Selling', 'Beta', 'ETF'")
                    if st.button("Explain This") and concept:
                        with st.spinner("Consulting financial knowledge base..."):
                            response = explain_financial_concept(concept, api_key=api_key)
                            st.session_state['chat_history'].append({"role": "user", "content": f"Explain: {concept}"})
                            st.session_state['chat_history'].append({"role": "bot", "content": response})
                            del st.session_state['quick_action']
                            st.rerun()
                
                elif action == 'portfolio':
                    if st.session_state['chatbot_context']:
                        st.info("📊 **Portfolio Analysis Mode Active**")
                        if st.button("Run Comprehensive Analysis"):
                            with st.spinner("Analyzing portfolio allocation, risk, and goals..."):
                                context = st.session_state['chatbot_context']
                                response = get_portfolio_suggestions(
                                    context['portfolio'],
                                    context['risk_profile'],
                                    context['financial_goal'],
                                    api_key=api_key
                                )
                                st.session_state['chat_history'].append({"role": "user", "content": "Please analyze my portfolio health."})
                                st.session_state['chat_history'].append({"role": "bot", "content": response})
                                del st.session_state['quick_action']
                                st.rerun()
                    else:
                        st.warning("⚠️ Please select a client profile (or Demo Client) from the sidebar first.")
                        if st.button("Cancel Action"):
                            del st.session_state['quick_action']
                            st.rerun()
                
                elif action == 'market':
                    st.info("📈 **Market Scout Mode Active**")
                    ticker = st.text_input("Which stock are you interested in?", placeholder="e.g. NVDA, TSLA")
                    if st.button("Scout Market") and ticker:
                        with st.spinner(f"Gathering intelligence on {ticker}..."):
                            query = f"What is the current market sentiment and outlook for {ticker}?"
                            response = chat_with_bot(query, api_key=api_key)
                            st.session_state['chat_history'].append({"role": "user", "content": f"What's the outlook for {ticker}?"})
                            st.session_state['chat_history'].append({"role": "bot", "content": response})
                            del st.session_state['quick_action']
                            st.rerun()
        
        # Main Chat Input
        if 'chat_input' not in st.session_state:
            st.session_state.chat_input = ""
            
        # Use native chat input if available (Streamlit > 1.24)
        if prompt := st.chat_input("Ask WealthBot anything..."):
            # Add user message immediately
            st.session_state['chat_history'].append({"role": "user", "content": prompt})
            
            # Force a rerun to show user message immediately? 
            # Actually st.chat_message handles this well without rerun usually, but we are appending to state.
            
            with st.chat_message("user", avatar="👤"):
                st.markdown(prompt)
            
            with st.chat_message("assistant", avatar="🤖"):
                with st.spinner("Thinking..."):
                    response = chat_with_bot(
                        prompt,
                        chat_history=st.session_state['chat_history'][:-1], # Exclude just added
                        context=st.session_state['chatbot_context'],
                        api_key=api_key
                    )
                    st.markdown(response)
            
            # Appenda assistant response
            st.session_state['chat_history'].append({"role": "bot", "content": response})
        
        # Sample questions footer
        if not st.session_state['chat_history']:
            st.markdown("---")
            st.caption("Try asking:")
            cols = st.columns(3)
            with cols[0]:
                st.button("🤔 Explain Value vs Growth", on_click=lambda: st.session_state['chat_history'].append({"role": "user", "content": "Explain Value vs Growth"}) or st.rerun())
            with cols[1]:
                st.button("🛡️ How to hedge risk?", on_click=lambda: st.session_state['chat_history'].append({"role": "user", "content": "How can I hedge my portfolio risk?"}) or st.rerun())
            with cols[2]:
                st.button("🔮 Future of Tech stocks", on_click=lambda: st.session_state['chat_history'].append({"role": "user", "content": "What is the future outlook for Tech stocks?"}) or st.rerun())

>>>>>>> parent of 37a5995 (Commit)
=======
import streamlit as st
import pandas as pd
import json
import os
import plotly.express as px
from utils.market_data import get_market_data, get_market_news, get_ticker_history, get_ticker_info, get_extended_market_info
from utils.ai_agent import configure_genai, get_portfolio_analysis, chat_with_agent, analyze_news_impact, generate_meeting_agenda, run_scenario_simulation
from utils.crew_agent import run_crew_analysis
from utils.chatbot_agent import chat_with_bot, get_investment_advice, explain_financial_concept, get_portfolio_suggestions
from dotenv import load_dotenv

# Load environment variables
load_dotenv()


# Page Config
st.set_page_config(page_title="WealthPilot | Accenture", layout="wide", page_icon="📈")

# Define the dialog function (must be at module level or before use)
# Define the dialog function (must be at module level or before use)
@st.dialog("💬 AI Client Assistant", width="large") 
def open_ai_assistant(client_data, portfolio_data, api_key):
    # Setup styles for the modal
    st.markdown("""
        <style>
        div[data-testid="stDialog"] div[role="dialog"] {
            width: 80vw; /* Attempt to make it wider via CSS fallback */
        }
        </style>
    """, unsafe_allow_html=True)

    # Initialize chat history
    if "popup_chat_history" not in st.session_state:
        st.session_state.popup_chat_history = []
        # Concise greeting
        st.session_state.popup_chat_history.append({
            "role": "model", 
            "content": "Hello! I'm ready to assist with this portfolio. click a suggestion below or type your question."
        })

    # --- Suggested Questions (Real-Time Scenarios) ---
    st.markdown("##### � Quick Actions: Real-Time Scenarios")
    
    # Helper to handle button click
    def ask_question(q):
        st.session_state.popup_chat_history.append({"role": "user", "content": q})
        st.session_state['trigger_response'] = q
    
    # 2 rows of 3 buttons
    r1c1, r1c2, r1c3 = st.columns(3)
    with r1c1:
        if st.button("📰 Audit News Impact", use_container_width=True, help="Check for negative news on top holdings today", key="btn_news_audit"):
             ask_question("Scan for any negative news or controversies regarding the top 3 holdings in this portfolio today. How should we react?")
             st.rerun()
    with r1c2:
        if st.button("📉 Market Drop Simulation", use_container_width=True, help="Simulate a 5% market drop", key="btn_drop_sim"):
             ask_question("If the S&P 500 drops 5% today, which assets in this portfolio will likely suffer the most? Estimate the impact.")
             st.rerun()
    with r1c3:
        if st.button("⚖️ Check Risk Drift", use_container_width=True, help="Is the portfolio too risky?", key="btn_risk_drift"):
             ask_question("Analyze if the current asset allocation has drifted from the client's 'Moderate' risk profile. Are we over-exposed to Tech?")
             st.rerun()
             
    r2c1, r2c2, r2c3 = st.columns(3)
    with r2c1:
        if st.button("🗓️ Pre-Meeting Brief", use_container_width=True, help="Prepare for a client call", key="btn_meet_prep"):
             ask_question("I have a call with this client in 10 mins. Give me a 3-point agenda focusing on their recent performance and a new investment idea.")
             st.rerun()
    with r2c2:
        if st.button("💸 Tax Loss Harvesting", use_container_width=True, help="Look for tax efficiency", key="btn_tax_loss"):
             ask_question("Identify potential candidates for tax-loss harvesting in this portfolio based on typical market performance (assume current prices).")
             st.rerun()
    with r2c3:
        if st.button("🔎 Competitor Analysis", use_container_width=True, help("Compare top holding to peers", key="btn_comp_anal")):
             ask_question("Take the largest single stock holding here and compare its recent performance against its top 2 competitors.")
             st.rerun()

    st.markdown("---")

    # Display chat messages (Scrollable container usually handled by Streamlit automatically)
    for msg in st.session_state.popup_chat_history:
        role = msg["role"]
        display_role = "assistant" if role == "model" or role == "bot" else "user"
        with st.chat_message(display_role):
            st.write(msg["content"])

    # Handle Triggered Response (from Buttons)
    if st.session_state.get('trigger_response'):
        prompt = st.session_state['trigger_response']
        del st.session_state['trigger_response'] # Clear trigger
        
        # Don't show user message again if it's already in history (which we did above)
        # But we need to generate response
        with st.chat_message("assistant"):
            with st.spinner("Analyzing context..."):
                context_str = f"""
                You are a sophisticated AI Wealth Assistant.
                **Current Focus:**
                Client: {client_data}
                Portfolio: {portfolio_data}
                **User Persona:** Wealth Manager.
                **Goal:** detailed, accurate, safe financial insights.
                """
                from utils.ai_agent import chat_with_agent
                response = chat_with_agent(prompt, context_str)
                st.write(response)
                st.session_state.popup_chat_history.append({"role": "model", "content": response})


    # Chat Input (Bottom)
    if prompt := st.chat_input("Ask about this client's portfolio..."):
        st.session_state.popup_chat_history.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.write(prompt)
            
        with st.chat_message("assistant"):
            with st.spinner("Analyzing context..."):
                # Construct focused context
                context_str = f"""
                You are a sophisticated AI Wealth Assistant.
                
                **Current Focus:**
                Client: {client_data}
                Portfolio: {portfolio_data}
                
                **User Persona:**
                The user is a Wealth Manager asking about this client, OR asking to simulate a response for the client.
                
                **Goal:**
                Provide detailed, accurate, and safe financial insights based on the provided portfolio.
                Address concerns about market analysis and client specifics.
                """
                
                from utils.ai_agent import chat_with_agent
                
                response = chat_with_agent(prompt, context_str)
                st.write(response)
                st.session_state.popup_chat_history.append({"role": "model", "content": response})
    
    # Footer tools
    col_clear, col_close = st.columns([1, 4])
    with col_clear:
        if st.button("🧹 Clear", help("Clear chat history")):
            st.session_state.popup_chat_history = []
            st.rerun()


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

if page == "Dashboard":
    st.title("Wealth Manager Dashboard")
    
    # Determine which data structure we're using
    is_new_structure = 'NetWorth' in df_clients.columns
    balance_col = 'NetWorth' if is_new_structure else 'Balance'
    id_col = 'ClientId' if is_new_structure else 'CustomerId'
    name_col = 'LastName' if is_new_structure else 'Surname'
    
    # Top Metrics
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("Total Clients", len(df_clients))
    with col2:
        total_aum = df_clients[balance_col].sum()
        st.metric("Total AUM", f"${total_aum:,.0f}")
    with col3:
        # Calculate average risk score
        risk_dist = df_clients['RiskProfile'].value_counts()
        avg_risk = "Balanced"  # Default
        if 'Moderate' in risk_dist.index:
            avg_risk = "Moderate"
        st.metric("Avg Risk Profile", avg_risk)
    with col4:
        if 'CreditScore' in df_clients.columns:
            churn_risk = df_clients[df_clients['CreditScore'] < 600].shape[0]
            st.metric("Low Credit Clients", churn_risk, delta_color="inverse")
        else:
            st.metric("Active Clients", df_clients['IsActiveMember'].sum() if 'IsActiveMember' in df_clients.columns else len(df_clients))

    st.markdown("### Client Overview")
    
    # Filter
    filter_risk = st.multiselect("Filter by Risk Profile", df_clients['RiskProfile'].unique())
    if filter_risk:
        filtered_df = df_clients[df_clients['RiskProfile'].isin(filter_risk)]
    else:
        filtered_df = df_clients
    
    # Display appropriate columns based on data structure
    if is_new_structure:
        display_cols = [id_col, 'FirstName', name_col, 'Age', 'Occupation', balance_col, 'RiskProfile', 'FinancialGoal']
        display_df = filtered_df[display_cols].copy()
        display_df = display_df.rename(columns={balance_col: 'Net Worth'})
    else:
        display_cols = [id_col, name_col, 'Age', balance_col, 'RiskProfile', 'FinancialGoal']
        display_df = filtered_df[display_cols].copy()
        display_df = display_df.rename(columns={balance_col: 'Balance'})
    
    st.dataframe(display_df, use_container_width=True)
    
    # Charts
    c1, c2 = st.columns(2)
    with c1:
        fig_risk = px.pie(df_clients, names='RiskProfile', title='Client Risk Distribution', hole=0.4)
        st.plotly_chart(fig_risk, use_container_width=True)
    with c2:
        # Geography chart - handle both structures
        if 'Location' in df_clients.columns:
            # Extract state from location for new structure
            df_clients['State'] = df_clients['Location'].str.split(',').str[-1].str.strip()
            fig_geo = px.bar(df_clients, x='State', y=balance_col, title='AUM by State')
        elif 'Geography' in df_clients.columns:
            fig_geo = px.bar(df_clients, x='Geography', y=balance_col, title='AUM by Geography')
        else:
            # Fallback: show by risk profile
            fig_geo = px.bar(df_clients, x='RiskProfile', y=balance_col, title='AUM by Risk Profile')
        st.plotly_chart(fig_geo, use_container_width=True)
elif page == "Client View":
    st.title("💼 Client Portfolio Command Center")
    st.markdown("##### *Strategic oversight and decision support system.*")
    st.markdown("---")

    # Determine data structure
    is_new_structure = 'ClientId' in df_clients.columns
    id_col = 'ClientId' if is_new_structure else 'CustomerId'
    
    # Client Selection Wrapper
    with st.container():
        # Layout: Selector (Left/Middle) | Spacer | Button (Far Right)
        col_sel, col_space, col_btn = st.columns([2, 2, 1])
        
        with col_sel:
            if is_new_structure:
                client_options = df_clients[id_col].astype(str) + " - " + df_clients['FirstName'] + " " + df_clients['LastName']
            else:
                client_options = df_clients[id_col].astype(str) + " - " + df_clients['Surname']
            
            client_id = st.selectbox("Select Client Account", client_options)
            selected_id = client_id.split(" - ")[0]
            
            # Ensure safe comparison by casting ID column to string
            client = df_clients[df_clients[id_col].astype(str) == selected_id].iloc[0]

        with col_btn:
            # Floating Action Button / Pop-up Trigger - Aligned to bottom of column to match selectbox
            st.write("") 
            st.write("") 
            if st.button("💬 Open AI Assistant", key="btn_ai_assist", help="Open AI Assistant", type="primary", use_container_width=True):
                 open_ai_assistant(client.to_dict(), json.loads(client['Portfolio']), api_key)

    # ---------------------------------------------------------
    # 1. High-Level Metrics Dashboard
    # ---------------------------------------------------------
    
    # Calculate some derived metrics for display
    portfolio = json.loads(client['Portfolio'])
    total_value = sum(portfolio.values())
    cash_est = total_value * 0.05 # Simulate 5% cash position for demo
    equity_est = total_value * 0.95
    
    m1, m2, m3, m4 = st.columns(4)
    with m1:
        st.metric("Total Assets (AUM)", f"${total_value:,.0f}", delta="+2.4% (MTD)")
    with m2:
        st.metric("Risk Profile", client['RiskProfile'], delta="Aligned")
    with m3:
        st.metric("Cash Position (Est.)", f"${cash_est:,.0f}", delta="-1.2%")
    with m4:
        st.metric("Financial Goal", client['FinancialGoal'][:15]+"...")

    st.markdown("###") # Spacer

    # ---------------------------------------------------------
    # 2. Main Workspace Layout
    # ---------------------------------------------------------
    col_left, col_right = st.columns([1, 2])

    # LEFT COLUMN: Client Snapshot & Holdings
    with col_left:
        with st.expander("👤 Client Profile Card", expanded=True):
            if is_new_structure:
                st.write(f"**Name:** {client['FirstName']} {client['LastName']}")
                st.write(f"**Age:** {client['Age']} | **State:** {client.get('Location', 'Unknown').split(',')[-1]}")
                st.write(f"**Occupation:** {client['Occupation']}")
                st.write(f"**Email:** {client['Email']}")
                st.write(f"**Phone:** {client['Phone']}")
            else:
                st.write(f"**Surname:** {client['Surname']}")
                st.write(f"**Credit Score:** {client['CreditScore']}")
            
            st.info(f"**Notes:** Long-term relationship. Prefers weekly updates.")

        st.subheader("📊 Asset Allocation")
        
        # Enrich Data for Table/Chart
        p_data = []
        
        # Fetch Real-Time Data (Batch)
        rt_tickers = list(portfolio.keys())
        rt_data = get_market_data(rt_tickers)
        
        for ticker, amount in portfolio.items():
            info = get_ticker_info(ticker)
            
            # Get real-time stats if available
            current_price = 0.0
            day_change = 0.0
            if not rt_data.empty and ticker in rt_data['Ticker'].values:
                row = rt_data[rt_data['Ticker'] == ticker].iloc[0]
                current_price = row['Price']
                day_change = row['PctChange']
            
            p_data.append({
                "Ticker": ticker,
                "Name": info['Name'],
                "Category": info['Category'],
                "Allocation": (amount/total_value)*100,
                "Value": amount,
                "Price": current_price,
                "Change": day_change
            })
        df_port = pd.DataFrame(p_data)

        # Donut Chart
        fig = px.pie(df_port, values='Value', names='Category', hole=0.6, color_discrete_sequence=px.colors.qualitative.Prism)
        fig.update_layout(showlegend=False, margin=dict(t=0, b=0, l=0, r=0), height=200)
        # Add text in center
        fig.add_annotation(text=f"{len(portfolio)}<br>Assets", showarrow=False, font_size=14)
        st.plotly_chart(fig, use_container_width=True)



    # RIGHT COLUMN: Strategy & Intelligence
    with col_right:
        st.subheader("🧠 Strategic Planning Engine")
        
        # Tabs for different Manager Actions
        tab_intel, tab_news, tab_sim, tab_crew = st.tabs([
            "🔍 Portfolio X-Ray", 
            "📰 Market Impact", 
            "⚠️ Stress Test", 
            "🧙‍♂️ Investment Committee"
        ])

        # --- Tab 1: AI Analysis (Portfolio X-Ray) ---
        with tab_intel:
            st.markdown("#### AI Health Check")
            st.caption("Generate an instant analysis of the portfolio against the client's goals.")
            
            if st.button("Run X-Ray Scan", type="primary"):
                with st.spinner("Analyzing diversification"):
                    tickers = list(portfolio.keys())
                    # 1. Basic Market Snapshot
                    market_summary = get_market_data(tickers).to_string()
                    # 2. Deep Dive Data (52wk, Volume, etc.)
                    extended_data = get_extended_market_info(tickers)
                    
                    sc = get_portfolio_analysis(client.to_dict(), market_summary, extended_data)
                    st.session_state['ai_analysis'] = sc
            
            if st.session_state.get('ai_analysis'):
                try:
                    # Parse JSON
                    analysis = json.loads(st.session_state['ai_analysis'])
                    
                    # --- Dashboard UI ---
                    # 1. Top Row: Score & Summary
                    col_score, col_sum = st.columns([1, 2])
                    with col_score:
                         score = analysis.get('health_score', 0)
                         st.metric("Portfolio Health Score", f"{score}/100")
                         st.progress(score / 100)
                    with col_sum:
                        st.markdown(f"**Executive Summary:**")
                        st.info(analysis.get('executive_summary', 'No summary provided.'))
                    
                    # 2. Key Insights Row
                    c1, c2, c3 = st.columns(3)
                    with c1:
                         st.write(f"**Risk Alignment:** {analysis.get('risk_alignment', 'Unknown')}")
                    with c2:
                        st.write(f"**Market Sentiment:** {analysis.get('market_sentiment', 'Unknown')}")
                    
                    # 3. Opportunities & Threats Cards
                    col_opp, col_thr = st.columns(2)
                    with col_opp:
                        st.success("🚀 Top Opportunities")
                        for item in analysis.get('top_opportunities', []):
                            st.markdown(f"**{item['ticker']}**: {item['reason']}")
                    
                    with col_thr:
                        st.error("⚠️ Top Threats")
                        for item in analysis.get('top_threats', []):
                            st.markdown(f"**{item['ticker']}**: {item['reason']}")

                    # 4. Action Plan
                    st.markdown("### ✅ Action Plan")
                    for step in analysis.get('action_plan', []):
                        st.markdown(f"- {step}")

                except json.JSONDecodeError:
                     # Fallback for old markdown responses or errors
                    st.markdown(st.session_state['ai_analysis'])
                except Exception as e:
                    st.error(f"Error rendering dashboard: {e}")
                    st.write(st.session_state['ai_analysis']) # Debug fallback
            else:
                st.info("Click 'Run X-Ray Scan' to generate insights.")

        # --- Tab 2: News Impact ---
        with tab_news:
            st.markdown("#### Real-time News Impact")
            col_n_btn, col_n_txt = st.columns([1,3])
            with col_n_btn:
                if st.button("Scan News"):
                    with st.spinner("Fetching global feeds..."):
                        tickers = list(portfolio.keys())
                        news_items = []
                        for t in tickers:
                            news_items.extend(get_market_news(t))
                        impact_analysis = analyze_news_impact(news_items[:5], portfolio, api_key=api_key)
                        st.session_state['news_impact'] = impact_analysis
            
            if st.session_state.get('news_impact'):
                st.warning(st.session_state['news_impact'], icon="⚠️")

        # --- Tab 3: Stress Test (Black Swan) ---
        with tab_sim:
            st.markdown("#### Scenario Simulation")
            st.caption("Test resilience against hypothetical market shocks.")
            
            scenario_input = st.selectbox("Select Scenario", [
                "Tech Sector Correction (-15%)", 
                "Interest Rate Spike (+200bps)", 
                "Global Recession",
                "Custom..."
            ])
            
            if scenario_input == "Custom...":
                scenario_input = st.text_input("Describe custom scenario")
            
            if st.button("Run Simulation"):
                 with st.spinner("Calculating VaR and drawdown..."):
                    sim_res = run_scenario_simulation(portfolio, scenario_input, client.to_dict(), api_key=api_key)
                    st.session_state['sim_result'] = sim_res
            
            if st.session_state.get('sim_result'):
                st.markdown(st.session_state['sim_result'])

        # --- Tab 4: Investment Committee (CrewAI) ---
        with tab_crew:
            st.markdown("####Autonomous Strategy Team")
            st.caption("Deploy a team of AI agents (Analyst, Risk Officer, Wealth Manager) to deliberate on this portfolio.")
            
            if st.button("Deploy Agent Crew", type="primary"):
                # Status Container for Real-time Feedback
                status_container = st.empty()
                def update_status_ui(msg):
                    status_container.info(f"🤖 {msg}")

                with st.spinner("Agents are deliberating..."):
                    tickers = list(portfolio.keys())
                    market_summary = get_market_data(tickers).to_string()
                    
                    results = run_crew_analysis(
                        client.to_dict(), 
                        portfolio, 
                        market_summary, 
                        api_key=api_key, 
                        status_callback=update_status_ui
                    )
                    st.session_state['crew_results'] = results
                    status_container.success("Strategy Session Adjourned!")
            
            if st.session_state.get('crew_results'):
                results = st.session_state['crew_results']
                
                exp_analyst = st.expander("📊 Market Analyst Report", expanded=True)
                with exp_analyst:
                    try:
                        d = json.loads(results.get("Market Analyst", "{}"))
                        c1, c2 = st.columns(2)
                        c1.markdown("**Opportunities**")
                        c1.dataframe(pd.DataFrame(d.get("opportunities", [])), hide_index=True)
                        c2.markdown("**Threats**")
                        c2.dataframe(pd.DataFrame(d.get("threats", [])), hide_index=True)
                    except:
                        st.write(results.get("Market Analyst"))

                exp_risk = st.expander("🛡️ Risk Officer Assessment", expanded=False)
                with exp_risk:
                     try:
                        d = json.loads(results.get("Risk Manager", "{}"))
                        st.metric("Risk Score (1-10)", d.get("risk_score"))
                        st.write(f"**Concerns:** {', '.join(d.get('concerns', []))}")
                     except:
                        st.write(results.get("Risk Manager"))

                exp_manager = st.expander("🎩 Wealth Manager Verdict", expanded=True)
                with exp_manager:
                    st.markdown(results.get("Wealth Manager"))

    # ---------------------------------------------------------
    # 2.5 Detailed Holdings (Full Width)
    # ---------------------------------------------------------
    st.markdown("###")
    st.markdown("### 📋 Portfolio Structure")
    st.dataframe(
        df_port[['Ticker', 'Name', 'Category', 'Price', 'Change', 'Allocation', 'Value']],
        column_config={
            "Ticker": st.column_config.TextColumn("Symbol", width="small"),
            "Name": st.column_config.TextColumn("Asset Name", width="medium"),
            "Category": st.column_config.TextColumn("Type", width="small"),
            "Price": st.column_config.NumberColumn("Live Price", format="$%.2f"),
            "Change": st.column_config.NumberColumn(
                "24h %", 
                format="%.2f%%", 
                help="Daily percentage change from NASDAQ/NYSE"
            ),
            "Allocation": st.column_config.ProgressColumn(
                "Weight %", 
                format="%.1f%%", 
                min_value=0, 
                max_value=100
            ),
            "Value": st.column_config.NumberColumn(
                "Market Value", 
                format="$%d",
                help="Current market value of the holding"
            )
        },
        use_container_width=True,
        hide_index=True,
        height=500  # Increased table size
    )

    # ---------------------------------------------------------
    # 3. Actions Footer
    # ---------------------------------------------------------
    st.markdown("---")
    col_act1, col_act2, col_act3 = st.columns(3)
    
    with col_act1:
        if st.button("📅 Draft Review Agenda"):
            with st.spinner("Drafting..."):
                agenda = generate_meeting_agenda(client.to_dict(), api_key=api_key)
                st.session_state['meeting_agenda'] = agenda
    
    with col_act2:
        if st.button("📄 Export PDF Report"):
            from fpdf import FPDF
            import tempfile
            # Quick PDF gen logic
            pdf = FPDF()
            pdf.add_page()
            pdf.set_font("Arial", size=12)
            pdf.cell(200, 10, txt=f"WealthPilot Report: {client.get('Surname', client.get('LastName'))}", ln=1, align='C')
            pdf.cell(200, 10, txt=f"Generated: {pd.Timestamp.now().strftime('%Y-%m-%d')}", ln=1, align='C')
            # Save to temp
            with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
                pdf.output(tmp.name)
                with open(tmp.name, "rb") as f:
                    st.download_button("Download File", f, file_name="Report.pdf")

    with col_act3:
        st.caption("Meeting agenda will appear here:")
        if st.session_state.get('meeting_agenda'):
            st.text_area("Agenda", st.session_state['meeting_agenda'], height=100)


elif page == "Market Intelligence":
    st.title("Market Intelligence")
    st.markdown("Real-time market tracking for wealth strategies.")
    
    # Ticker names mapping
    ticker_names = {
        "SPY": "S&P 500 ETF",
        "QQQ": "Nasdaq 100 ETF",
        "IWM": "Russell 2000 ETF",
        "GLD": "Gold ETF",
        "BND": "Bond ETF",
        "BTC-USD": "Bitcoin"
    }
    
    tickers = list(ticker_names.keys())
    data = get_market_data(tickers)
    
    if not data.empty:
        # Add full name column
        data['Name'] = data['Ticker'].map(ticker_names)
        data = data[['Ticker', 'Name', 'Price', 'Change', 'PctChange']]
        st.dataframe(data, use_container_width=True)
        
        # Price History Chart
        st.subheader("Price History")
        
        # Create selectbox options with full names
        ticker_options = [f"{t} - {ticker_names[t]}" for t in tickers]
        sel_option = st.selectbox("Select Ticker for Detail", ticker_options)
        sel_ticker = sel_option.split(" - ")[0]
        
        # Fetch history
        history = get_ticker_history(sel_ticker, period="1mo")
        
        if not history.empty:
            fig_history = px.line(history, x='Date', y='Close', title=f'{ticker_names[sel_ticker]} - 1 Month Price History')
            fig_history.update_layout(xaxis_title="Date", yaxis_title="Price (USD)")
            st.plotly_chart(fig_history, use_container_width=True)
            
            # Also show current price metric
            row = data[data['Ticker'] == sel_ticker].iloc[0]
            st.metric(ticker_names[sel_ticker], f"${row['Price']}", f"{row['PctChange']}%")
        else:
            st.warning(f"Unable to fetch history for {sel_ticker}")
    else:
        st.warning("Unable to fetch market data.")

elif page == "🤖 AI Chatbot":
    st.title("🤖 WealthBot - Your Personal Investment Guide")
    st.markdown("##### *Your 24/7 partner for financial clarity and portfolio growth.*")
    
    # Create two columns for layout
    col_main, col_sidebar = st.columns([2, 1])
    
    with col_sidebar:
        st.markdown("### 🛠️ Assistant Tools")
        
        # Quick action buttons in an expander
        with st.expander("🚀 Quick Actions", expanded=True):
            if st.button("💡 Explain a Concept", help("Get simple explanations for complex financial terms")):
                st.session_state['quick_action'] = 'explain'
            
            if st.button("📊 Portfolio Checkup", help("Analyze your current holdings and risk")):
                st.session_state['quick_action'] = 'portfolio'
            
            if st.button("📈 Market Outlook", help("Get the latest trends on specific stocks")):
                st.session_state['quick_action'] = 'market'
            
            if st.button("🔄 Start Over", type="secondary"):
                st.session_state['chat_history'] = []
                st.session_state['chatbot_context'] = None
                st.rerun()

        st.markdown("---")
        
        # Context selector with Demo option
        st.markdown("### 👤 Client Context")
        st.info("Select a client profile to give WealthBot awareness of your financial situation.")
        
        client_options = ["None", "🔵 Demo Client (Example)"]
        if not df_clients.empty:
            # Check if new data structure exists
            if 'FirstName' in df_clients.columns and 'LastName' in df_clients.columns:
                real_clients = df_clients['ClientId'].astype(str) + " - " + df_clients['FirstName'] + " " + df_clients['LastName']
            else:
                # Fallback to old structure
                real_clients = df_clients['CustomerId'].astype(str) + " - " + df_clients['Surname']
            client_options.extend(real_clients.tolist())
            
        selected_client = st.selectbox("Select Profile:", client_options)
        
        if selected_client == "🔵 Demo Client (Example)":
            # Dummy Data
            dummy_context = {
                "client_name": "Alex Taylor",
                "age": 42,
                "risk_profile": "Growth",
                "financial_goal": "Early Retirement",
                "occupation": "Software Architect",
                "net_worth": 1250000,
                "portfolio": {"AAPL": 50000, "VTI": 100000, "BND": 20000, "TSLA": 15000},
                "time_horizon": "15 years"
            }
            st.session_state['chatbot_context'] = dummy_context
            st.success(f"✅ Loaded Demo Profile: {dummy_context['client_name']}")
            
            # Pre-load dummy chat if empty
            if not st.session_state['chat_history']:
                 st.session_state['chat_history'] = [
                    {"role": "user", "content": "Hi WealthBot, can you check if my portfolio is aggressive enough for early retirement?"},
                    {"role": "bot", "content": f"Hello Alex! 👋\n\nI see you're aiming for **Early Retirement** with a **Growth** risk profile. Currently, your portfolio is heavily weighted towards Equities (AAPL, VTI, TSLA), which aligns well with a growth strategy.\n\nHowever, you have about 10% in Bonds (BND). For a 15-year horizon, this is a reasonable safety net, but if you want to maximize growth, you might consider diversifying into international markets or small-cap ETFs to boost potential returns.\n\nWould you like me to simulate a scenario where we increase your equity exposure?"}
                ]
            
            with st.expander("View Demo Details"):
                st.json(dummy_context)

        elif selected_client != "None":
            client_id = selected_client.split(" - ")[0]
            
            # Handle both old and new data structures
            if 'ClientId' in df_clients.columns:
                client_data = df_clients[df_clients['ClientId'] == client_id].iloc[0]
            else:
                client_data = df_clients[df_clients['CustomerId'] == client_id].iloc[0]
            
            # Build context
            context = {
                "client_name": f"{client_data.get('FirstName', '')} {client_data.get('LastName', client_data.get('Surname', ''))}",
                "age": client_data.get('Age'),
                "risk_profile": client_data.get('RiskProfile'),
                "financial_goal": client_data.get('FinancialGoal'),
                "portfolio": json.loads(client_data['Portfolio']) if isinstance(client_data['Portfolio'], str) else client_data['Portfolio']
            }
            
            # Add new fields if available
            if 'Occupation' in client_data:
                context['occupation'] = client_data['Occupation']
            if 'NetWorth' in client_data:
                context['net_worth'] = client_data['NetWorth']
            if 'TimeHorizon' in client_data:
                context['time_horizon'] = client_data['TimeHorizon']
            
            st.session_state['chatbot_context'] = context
            st.success(f"✅ Context set for {context['client_name']}")
            
            with st.expander("View Context"):
                st.json(context)
    
    with col_main:
        # Chat Interface
        st.markdown("### 💬 Conversation")
        
        # Use a container for the chat history
        chat_container = st.container()
        
        with chat_container:
            if not st.session_state['chat_history']:
                st.markdown(
                    """
                    <div style="background-color: #f0f2f6; padding: 20px; border-radius: 10px; margin-bottom: 20px;">
                        <h4>👋 Welcome to WealthPilot AI!</h4>
                        <p>I'm here to help you navigate the financial markets. You can ask me to:</p>
                        <ul>
                            <li>Analyze your current portfolio risk.</li>
                            <li>Explain complex financial jargon.</li>
                            <li>Suggest investment strategies based on your goals.</li>
                        </ul>
                        <p><i>Try selecting "Demo Client" in the sidebar to see an example!</i></p>
                    </div>
                    """, 
                    unsafe_allow_html=True
                )
            
            # Display chat messages
            for msg in st.session_state['chat_history']:
                role = msg['role']
                if role == 'user':
                    with st.chat_message("user", avatar="👤"):
                        st.markdown(msg['content'])
                else:
                    with st.chat_message("assistant", avatar="🤖"):
                        st.markdown(msg['content'])
        
        # Handle quick actions logic (inputs)
        if 'quick_action' in st.session_state:
            action = st.session_state['quick_action']
            with st.container(): # Group inputs
                st.markdown("---")
                if action == 'explain':
                    st.info("🔍 **Explainer Mode Active**")
                    concept = st.text_input("What term or concept explains?", placeholder="e.g. 'Short Selling', 'Beta', 'ETF'")
                    if st.button("Explain This") and concept:
                        with st.spinner("Consulting financial knowledge base..."):
                            response = explain_financial_concept(concept, api_key=api_key)
                            st.session_state['chat_history'].append({"role": "user", "content": f"Explain: {concept}"})
                            st.session_state['chat_history'].append({"role": "bot", "content": response})
                            del st.session_state['quick_action']
                            st.rerun()
                
                elif action == 'portfolio':
                    if st.session_state['chatbot_context']:
                        st.info("📊 **Portfolio Analysis Mode Active**")
                        if st.button("Run Comprehensive Analysis"):
                            with st.spinner("Analyzing portfolio allocation, risk, and goals..."):
                                context = st.session_state['chatbot_context']
                                response = get_portfolio_suggestions(
                                    context['portfolio'],
                                    context['risk_profile'],
                                    context['financial_goal'],
                                    api_key=api_key
                                )
                                st.session_state['chat_history'].append({"role": "user", "content": "Please analyze my portfolio health."})
                                st.session_state['chat_history'].append({"role": "bot", "content": response})
                                del st.session_state['quick_action']
                                st.rerun()
                    else:
                        st.warning("⚠️ Please select a client profile (or Demo Client) from the sidebar first.")
                        if st.button("Cancel Action"):
                            del st.session_state['quick_action']
                            st.rerun()
                
                elif action == 'market':
                    st.info("📈 **Market Scout Mode Active**")
                    ticker = st.text_input("Which stock are you interested in?", placeholder="e.g. NVDA, TSLA")
                    if st.button("Scout Market") and ticker:
                        with st.spinner(f"Gathering intelligence on {ticker}..."):
                            query = f"What is the current market sentiment and outlook for {ticker}?"
                            response = chat_with_bot(query, api_key=api_key)
                            st.session_state['chat_history'].append({"role": "user", "content": f"What's the outlook for {ticker}?"})
                            st.session_state['chat_history'].append({"role": "bot", "content": response})
                            del st.session_state['quick_action']
                            st.rerun()
        
        # Main Chat Input
        if 'chat_input' not in st.session_state:
            st.session_state.chat_input = ""
            
        # Use native chat input if available (Streamlit > 1.24)
        if prompt := st.chat_input("Ask WealthBot anything..."):
            # Add user message immediately
            st.session_state['chat_history'].append({"role": "user", "content": prompt})
            
            # Force a rerun to show user message immediately? 
            # Actually st.chat_message handles this well without rerun usually, but we are appending to state.
            
            with st.chat_message("user", avatar="👤"):
                st.markdown(prompt)
            
            with st.chat_message("assistant", avatar="🤖"):
                with st.spinner("Thinking..."):
                    response = chat_with_bot(
                        prompt,
                        chat_history=st.session_state['chat_history'][:-1], # Exclude just added
                        context=st.session_state['chatbot_context'],
                        api_key=api_key
                    )
                    st.markdown(response)
            
            # Appenda assistant response
            st.session_state['chat_history'].append({"role": "bot", "content": response})
        
        # Sample questions footer
        if not st.session_state['chat_history']:
            st.markdown("---")
            st.caption("Try asking:")
            cols = st.columns(3)
            with cols[0]:
                st.button("🤔 Explain Value vs Growth", on_click=lambda: st.session_state['chat_history'].append({"role": "user", "content": "Explain Value vs Growth"}) or st.rerun())
            with cols[1]:
                st.button("🛡️ How to hedge risk?", on_click=lambda: st.session_state['chat_history'].append({"role": "user", "content": "How can I hedge my portfolio risk?"}) or st.rerun())
            with cols[2]:
                st.button("🔮 Future of Tech stocks", on_click=lambda: st.session_state['chat_history'].append({"role": "user", "content": "What is the future outlook for Tech stocks?"}) or st.rerun())

>>>>>>> parent of 37a5995 (Commit)
