"""
main.py
Main execution script for the Market Surface Projection Engine.
"""
import pandas as pd
from src.data import fetch_data, compute_log_returns
from src.surface import rolling_surface
from src.signals import compute_signals
from src.backtest import backtest
from src.visualize import plot_all_projections, plot_equity_curve, plot_signal_heatmap, plot_all_in_one

if __name__ == "__main__":
    # 1. Parameters
    tickers = ["AAPL", "MSFT", "SPY", "TSLA", "GOOG", "AMZN", "META", "NVDA"]
    start = "2020-01-01"
    end = "2024-01-01"
    window = 20
    threshold = 0.001
    mode = "mean"  # or "volatility"

    # 2. Data
    prices = fetch_data(tickers, start, end)
    returns = compute_log_returns(prices)

    # 3. Surface
    surface = rolling_surface(returns, window=window, mode=mode)

    # 4. Trading signals
    signals = compute_signals(surface, threshold=threshold)

    # 5. Backtest
    strat_equity, bh_equity = backtest(signals, returns.loc[signals.index])

    # 6. Visualization: only 3D projections stacked vertically
    plot_all_in_one(surface)
