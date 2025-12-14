import streamlit as st
import yfinance as yf
import matplotlib.pyplot as plt

# Set up the title for your Streamlit dashboard
st.title("Bursa Stock Visualization Dashboard")

# Input for stock ticker symbol
stock_symbol = st.text_input("Enter Bursa Stock Ticker (e.g., NFLX):", "NFLX")

# Fetch stock data from Yahoo Finance
stock_data = yf.download(stock_symbol, period="1y", interval="1d")
stock = yf.Ticker(stock_symbol)

# Check if stock data is available
if stock_data.empty:
    st.write("No data found for the stock ticker. Please try again.")
else:
    # Display stock data table
    st.subheader(f"Stock Data for {stock_symbol}")
    st.write(stock_data)

    # Plot historical stock data
    st.subheader("Stock Price Chart (Closing Price)")
    plt.figure(figsize=(10, 5))
    plt.plot(stock_data['Close'], label='Close Price')
    plt.title(f'{stock_symbol} Stock Price')
    plt.xlabel('Date')
    plt.ylabel('Price (MYR)')
    plt.legend(loc='best')
    st.pyplot(plt)

    # Show more plots for Open, High, and Low prices
    st.subheader("Open, High, Low Prices")
    fig, ax = plt.subplots(figsize=(10, 5))
    ax.plot(stock_data['Open'], label="Open Price", color="blue")
    ax.plot(stock_data['High'], label="High Price", color="green")
    ax.plot(stock_data['Low'], label="Low Price", color="red")
    ax.set_title(f"{stock_symbol} Stock Prices (Open, High, Low)")
    ax.set_xlabel('Date')
    ax.set_ylabel('Price (MYR)')
    ax.legend(loc="best")
    st.pyplot(fig)

    # Fetch and display financial data (Income Statement)
    st.subheader(f"Financial Data: Income Statement for {stock_symbol}")

    # Retrieve the income statement
    income_statement = stock.financials
    if income_statement.empty:
        st.write("No financial data available.")
    else:
        # Display the income statement table
        st.write(income_statement)

        # Visualize relevant financial metrics: Revenue, Net Income, and EPS
        st.subheader("Financial Metrics Visualization")

        # Plot Revenue
        plt.figure(figsize=(10, 5))
        revenue = income_statement.loc['Total Revenue']
        plt.plot(revenue, label="Revenue", color="orange")
        plt.title(f'{stock_symbol} Revenue')
        plt.xlabel('Year')
        plt.ylabel('Revenue (MYR)')
        plt.legend(loc='best')
        st.pyplot(plt)

        # Plot Net Income
        plt.figure(figsize=(10, 5))
        net_income = income_statement.loc['Net Income']
        plt.plot(net_income, label="Net Income", color="green")
        plt.title(f'{stock_symbol} Net Income')
        plt.xlabel('Year')
        plt.ylabel('Net Income (MYR)')
        plt.legend(loc='best')
        st.pyplot(plt)

        # Plot Earnings Per Share (EPS)
        plt.figure(figsize=(10, 5))
        eps = income_statement.loc['Diluted EPS']
        plt.plot(eps, label="Earnings Per Share (EPS)", color="blue")
        plt.title(f'{stock_symbol} Earnings Per Share (EPS)')
        plt.xlabel('Year')
        plt.ylabel('EPS (MYR)')
        plt.legend(loc='best')
        st.pyplot(plt)






