import pytest

pd = pytest.importorskip("pandas")
pytest.importorskip("numpy")

from src.stock_dashboard.forecasting import Forecaster


def test_predict_next_close_returns_float():
    series = pd.Series([100, 101, 102, 103, 105, 106, 108, 109])
    forecaster = Forecaster(lookback=6)

    prediction = forecaster.predict_next_close(series)

    assert isinstance(prediction, float)
    assert prediction > 0


def test_predict_next_close_requires_minimum_points():
    series = pd.Series([100, 101, 102, 103])
    forecaster = Forecaster()

    with pytest.raises(ValueError, match="at least 5"):
        forecaster.predict_next_close(series)
