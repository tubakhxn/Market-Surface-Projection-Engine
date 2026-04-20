"""
signals.py
Generates trading signals from the surface gradient.
"""
import numpy as np
import pandas as pd

def compute_signals(surface, threshold=0.001):
    """
    Compute gradient along time axis (X) for each asset (Y).
    BUY if gradient > threshold, SELL if < -threshold.
    Returns a DataFrame of signals: 1=BUY, -1=SELL, 0=HOLD.
    """
    grad = np.gradient(surface.values, axis=0)
    signals = np.where(grad > threshold, 1, np.where(grad < -threshold, -1, 0))
    return pd.DataFrame(signals, index=surface.index, columns=surface.columns)
