from __future__ import annotations

import numpy as np
import pandas as pd


class Forecaster:
    """Simple robust forecaster that can run without external model artifacts.

    Uses a weighted blend of:
    - linear trend from recent history
    - short moving average momentum
    """

    def __init__(self, lookback: int = 60) -> None:
        self.lookback = lookback

    def predict_next_close(self, close_series: pd.Series) -> float:
        if close_series is None or close_series.empty:
            raise ValueError("close_series cannot be empty")

        values = close_series.dropna().to_numpy(dtype=float)
        if values.size < 5:
            raise ValueError("Need at least 5 data points to generate forecast")

        window = values[-self.lookback :] if values.size > self.lookback else values
        x = np.arange(window.size)

        slope, intercept = np.polyfit(x, window, 1)
        trend_next = intercept + slope * (window.size)

        sma_short = np.mean(window[-5:])
        sma_long = np.mean(window[-20:]) if window.size >= 20 else np.mean(window)
        momentum_next = window[-1] + (sma_short - sma_long) * 0.5

        prediction = 0.6 * trend_next + 0.4 * momentum_next
        floor = np.min(window) * 0.7
        ceiling = np.max(window) * 1.3

        return float(np.clip(prediction, floor, ceiling))
