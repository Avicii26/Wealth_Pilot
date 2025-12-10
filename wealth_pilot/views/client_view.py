import streamlit as st
import json
import pandas as pd
import plotly.express as px
from utils.market_data import get_market_data, get_extended_market_info, get_market_news
from utils.ai_agent import get_portfolio_analysis, chat_with_agent, analyze_news_impact, generate_meeting_agenda, run_scenario_simulation
from utils.crew_agent import run_crew_analysis

# Define the dialog function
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
    st.markdown("##### ⚡ Quick Actions: Real-Time Scenarios")
    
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
        if st.button("🔎 Competitor Analysis", use_container_width=True, help="Compare top holding to peers", key="btn_comp_anal"):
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
                response = chat_with_agent(prompt, context_str, api_key=api_key)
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
                
                response = chat_with_agent(prompt, context_str, api_key=api_key)
                st.write(response)
                st.session_state.popup_chat_history.append({"role": "model", "content": response})
    
    # Footer tools
    col_clear, col_close = st.columns([1, 4])
    with col_clear:
        if st.button("🧹 Clear", help("Clear chat history")):
            st.session_state.popup_chat_history = []
            st.rerun()

def render_client_view(df_clients, api_key):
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
            # Basic fallback if get_ticker_info missing
            info = {'Name': ticker, 'Category': 'Stock'} 
            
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
                    
                    sc = get_portfolio_analysis(client.to_dict(), market_summary, extended_data, api_key=api_key)
                    st.session_state['ai_analysis'] = sc
            
            if st.session_state.get('ai_analysis'):
                try:
                    # Parse JSON
                    analysis = json.loads(st.session_state['ai_analysis'])
                    
                    if "error" in analysis:
                        st.error(f"AI Analysis Failed: {analysis['error']}")
                    else:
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
                
                # Check if results is a dictionary
                if not isinstance(results, dict):
                    st.error(f"Unexpected results format: {results}")
                else:
                    exp_analyst = st.expander("📊 Market Analyst Report", expanded=True)
                    with exp_analyst:
                        try:
                            analyst_result = results.get("Market Analyst", "{}")
                            d = json.loads(analyst_result)
                            c1, c2 = st.columns(2)
                            c1.markdown("**Opportunities**")
                            c1.dataframe(pd.DataFrame(d.get("opportunities", [])), hide_index=True)
                            c2.markdown("**Threats**")
                            c2.dataframe(pd.DataFrame(d.get("threats", [])), hide_index=True)
                        except json.JSONDecodeError:
                            st.write(results.get("Market Analyst", "No data available"))
                        except Exception as e:
                            st.error(f"Error displaying analyst report: {e}")
                            st.write(results.get("Market Analyst", "No data available"))

                    exp_risk = st.expander("🛡️ Risk Officer Assessment", expanded=False)
                    with exp_risk:
                        try:
                            risk_result = results.get("Risk Manager", "{}")
                            d = json.loads(risk_result)
                            st.metric("Risk Score (0-100)", d.get("risk_score", "N/A"))
                            st.write(f"**Risk Level:** {d.get('risk_level', 'Unknown')}")
                            st.write(f"**Summary:** {d.get('summary', 'No summary available')}")
                            st.write(f"**Concerns:** {', '.join(d.get('concerns', []))}")
                        except json.JSONDecodeError:
                            st.write(results.get("Risk Manager", "No data available"))
                        except Exception as e:
                            st.error(f"Error displaying risk assessment: {e}")
                            st.write(results.get("Risk Manager", "No data available"))

                    exp_manager = st.expander("🎩 Wealth Manager Verdict", expanded=True)
                    with exp_manager:
                        manager_result = results.get("Wealth Manager", "No strategy available")
                        st.markdown(manager_result)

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
