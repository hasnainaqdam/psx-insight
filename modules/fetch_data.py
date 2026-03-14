# Step 1: Import the libraries we need
import yfinance as yf
import pandas as pd

# Step 2: Function to get stock price history
def get_stock_prices(ticker, period="1y"):
    """
    Downloads price history for a given ticker.
    ticker  = company code e.g. "OGDC.KA"
    period  = how far back: "1mo", "6mo", "1y", "5y"
    """
    stock = yf.Ticker(ticker)
    history = stock.history(period=period)
    return history

# Step 3: Function to get financial statements
def get_financials(ticker):
    """
    Downloads income statement, balance sheet, cash flows.
    """
    stock = yf.Ticker(ticker)
    info       = stock.info           # company info dict
    income     = stock.financials       # income statement
    balance    = stock.balance_sheet    # balance sheet
    cashflow   = stock.cashflow         # cash flow statement
    return info, income, balance, cashflow

# Step 4: Test it — run this file directly to check
if __name__ == "__main__":
    prices = get_stock_prices("OGDC.KA")
    print(prices.tail(5))   # shows last 5 rows