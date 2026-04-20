"""
surface.py
Constructs the 3D surface matrix from returns data.
"""
import numpy as np
import pandas as pd

def rolling_surface(returns, window=20, mode="mean"):
    """
    Create a 2D surface matrix:
    X: time index
    Y: asset index
    Z: rolling mean or volatility
    """
    if mode == "mean":
        surface = returns.rolling(window).mean()
    elif mode == "volatility":
        surface = returns.rolling(window).std()
    else:
        raise ValueError("mode must be 'mean' or 'volatility'")
    return surface.dropna()
