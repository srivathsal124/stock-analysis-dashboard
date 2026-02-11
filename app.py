import streamlit as st
import yfinance as yf
import pandas as pd
import matplotlib.pyplot as plt

st.title("📈 Stock Analysis Dashboard")

ticker = st.text_input("Enter Stock Ticker (Example: AAPL, TCS.NS)", "AAPL")

if ticker:
    data = yf.download(ticker, period="1y")

    if not data.empty:

        st.subheader("Stock Data")
        st.write(data.tail())

        # Closing Price Chart
        st.subheader("Closing Price Chart")

        fig, ax = plt.subplots()
        ax.plot(data['Close'])
        ax.set_title(f"{ticker} Closing Price")
        ax.set_xlabel("Date")
        ax.set_ylabel("Price")

        st.pyplot(fig)

        # Moving Average
        st.subheader("50 Day Moving Average")

        data['MA50'] = data['Close'].rolling(50).mean()

        fig2, ax2 = plt.subplots()
        ax2.plot(data['Close'], label="Close Price")
        ax2.plot(data['MA50'], label="50 Day MA")
        ax2.legend()

        st.pyplot(fig2)

    else:
        st.error("Invalid ticker symbol. Please try again.")