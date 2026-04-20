"""
backtest.py
Backtests trading signals and computes performance metrics.
"""
import numpy as np
import pandas as pd

def backtest(signals, returns):
    """
    Simulate strategy: long when BUY, short when SELL, flat otherwise.
    Returns equity curve and buy-and-hold curve.
    """
    strat_returns = (signals.shift(1) * returns).sum(axis=1) / signals.shape[1]
    strat_equity = (1 + strat_returns).cumprod()
    bh_returns = returns.mean(axis=1)
    bh_equity = (1 + bh_returns).cumprod()
    return strat_equity, bh_equity
