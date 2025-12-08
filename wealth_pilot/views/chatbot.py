import streamlit as st
import json
from utils.chatbot_agent import chat_with_bot

def render_chatbot(df_clients, api_key):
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
            else:
                for msg in st.session_state['chat_history']:
                    role = msg['role']
                    
                    # Display appropriate icon
                    if role == "user":
                        with st.chat_message("user"):
                            st.write(msg['content'])
                    else:
                        with st.chat_message("assistant"):
                            st.write(msg['content'])
        
        # Input Area (Fixed at bottom)
        user_input = st.chat_input("Type your question here...")
        
        if user_input:
            # Add user message to history
            st.session_state['chat_history'].append({"role": "user", "content": user_input})
            
            # Re-render to show user message
            st.rerun()
            
    # Handle response generation (after rerun)
    if st.session_state['chat_history'] and st.session_state['chat_history'][-1]['role'] == "user":
        user_msg = st.session_state['chat_history'][-1]['content']
        
        with col_main:
             with st.chat_message("assistant"):
                with st.spinner("Thinking..."):
                     # Check for quick actions logic
                     context = st.session_state.get('chatbot_context')
                     response = chat_with_bot(user_msg, st.session_state['chat_history'][:-1], context, api_key=api_key)
                     st.write(response)
                     
                     st.session_state['chat_history'].append({"role": "bot", "content": response})
                     st.rerun()
