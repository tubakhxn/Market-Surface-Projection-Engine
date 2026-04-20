"""
data.py
Fetches and preprocesses market data using yfinance.
"""
import yfinance as yf
import pandas as pd
import numpy as np

def fetch_data(tickers, start, end):
    """
    Download adjusted close prices for given tickers and date range.
    Returns a DataFrame with aligned dates and forward-filled missing values.
    """
    data = yf.download(tickers, start=start, end=end)
    # yfinance returns MultiIndex columns: (Price, Ticker)
    # Select 'Close' price for each ticker
    if isinstance(data.columns, pd.MultiIndex):
        close = data['Close']
    else:
        close = data
    close = close.ffill().dropna()
    return close

def compute_log_returns(prices):
    """
    Compute daily log returns from price DataFrame.
    """
    return np.log(prices / prices.shift(1)).dropna()
