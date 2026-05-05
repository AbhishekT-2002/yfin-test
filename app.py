import streamlit as st
import yfinance as yf
import pandas as pd

st.set_page_config(page_title="yfinance Data Explorer", layout="wide")
st.title("📈 yfinance Data Explorer")
st.markdown("Enter a ticker below to fetch and inspect its raw data structures.")

# User input
ticker_symbol = st.text_input("Enter Ticker Symbol (e.g., AAPL, RELIANCE.NS, ^NSEI, EURUSD=X)", "AAPL").upper()

if ticker_symbol:
    # Initialize the yfinance Ticker object
    ticker = yf.Ticker(ticker_symbol)
    
    st.header(f"Raw Data for {ticker_symbol}")
    
    # Using tabs to organize the massive amount of data returned
    tab1, tab2, tab3, tab4 = st.tabs([
        "Info (Fundamentals/Meta)", 
        "Historical Prices", 
        "Financial Statements", 
        "Corporate Actions"
    ])
    
    with tab1:
        st.subheader("Ticker `.info` Dictionary")
        try:
            info_data = ticker.info
            # Streamlit renders dictionaries beautifully as collapsible JSON trees
            st.json(info_data)
        except Exception as e:
            st.error(f"Could not fetch info: {e}")

    with tab2:
        st.subheader("Historical Data (`.history()`)")
        col1, col2 = st.columns([1, 4])
        with col1:
            period = st.selectbox("Select Time Period", ["1d", "5d", "1mo", "6mo", "1y", "5y", "max"], index=2)
            interval = st.selectbox("Select Interval", ["1m", "5m", "15m", "1h", "1d", "1wk", "1mo"], index=4)
        with col2:
            try:
                # Fetch the pandas DataFrame
                history_df = ticker.history(period=period, interval=interval)
                st.dataframe(history_df, use_container_width=True)
                
                if not history_df.empty:
                    st.line_chart(history_df['Close'])
            except Exception as e:
                st.error(f"Could not fetch history: {e}")
            
    with tab3:
        st.subheader("Financial Statements")
        st.markdown("These return Pandas DataFrames where rows are line items and columns are dates.")
        
        st.write("### Income Statement (`.financials`)")
        try:
            st.dataframe(ticker.financials, use_container_width=True)
        except Exception: st.write("No data available.")

        st.write("### Balance Sheet (`.balance_sheet`)")
        try:
            st.dataframe(ticker.balance_sheet, use_container_width=True)
        except Exception: st.write("No data available.")
            
        st.write("### Cash Flow (`.cashflow`)")
        try:
            st.dataframe(ticker.cashflow, use_container_width=True)
        except Exception: st.write("No data available.")

    with tab4:
        st.subheader("Corporate Actions")
        col1, col2 = st.columns(2)
        with col1:
            st.write("### Dividends (`.dividends`)")
            try:
                st.dataframe(ticker.dividends, use_container_width=True)
            except Exception: st.write("No data available.")
        with col2:
            st.write("### Splits (`.splits`)")
            try:
                st.dataframe(ticker.splits, use_container_width=True)
            except Exception: st.write("No data available.")