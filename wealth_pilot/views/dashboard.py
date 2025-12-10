import streamlit as st
import plotly.express as px

def render_dashboard(df_clients):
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
