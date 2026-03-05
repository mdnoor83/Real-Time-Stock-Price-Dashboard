import pytest

pd = pytest.importorskip("pandas")
pytest.importorskip("yfinance")

from src.stock_dashboard.data import next_business_day


def test_next_business_day_skips_weekend():
    friday = pd.Timestamp("2025-01-03")
    monday = next_business_day(friday)

    assert monday.weekday() == 0
    assert monday == pd.Timestamp("2025-01-06")
