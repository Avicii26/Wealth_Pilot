import streamlit as st
import plotly.express as px
from utils.market_data import get_market_data, get_ticker_history

def render_market_intelligence():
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
