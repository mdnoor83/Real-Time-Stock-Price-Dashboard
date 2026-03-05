from __future__ import annotations

from datetime import datetime

import pandas as pd
import yfinance as yf


REQUIRED_COLUMNS = ["Open", "High", "Low", "Close", "Volume"]


def fetch_stock_data(ticker: str, period: str = "1y", interval: str = "1d") -> pd.DataFrame:
    """Fetch stock data and ensure a clean schema for downstream forecasting."""
    data = yf.download(ticker, period=period, interval=interval, auto_adjust=True, progress=False)

    if data.empty:
        raise ValueError(f"No market data returned for ticker '{ticker}'.")

    missing = [column for column in REQUIRED_COLUMNS if column not in data.columns]
    if missing:
        raise ValueError(f"Data for '{ticker}' is missing required columns: {missing}")

    clean = data[REQUIRED_COLUMNS].copy().dropna()
    if clean.empty:
        raise ValueError(f"Data for '{ticker}' is empty after cleaning.")

    clean.index = pd.to_datetime(clean.index)
    clean.index.name = "Date"

    return clean


def next_business_day(date_value: datetime | pd.Timestamp) -> pd.Timestamp:
    """Get next business day for plotting the forecast point."""
    ts = pd.Timestamp(date_value)
    return ts + pd.tseries.offsets.BDay(1)
