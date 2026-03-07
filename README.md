# Real-Time Stock Price Dashboard

Production-ready interactive dashboard for **live stock tracking + AI-style next-day forecasting**.

## Features
- Live market data via Yahoo Finance (`yfinance`)
- Interactive Plotly Dash chart with auto-refresh every 30s
- Robust next-day forecast from recent trend + momentum
- Graceful error handling in callbacks
- Deployable with Docker or Gunicorn
- Unit tests for forecasting and date utilities
- Environment doctor script for troubleshooting setup errors

## Project Structure
```text
.
├── app.py
├── src/stock_dashboard/
│   ├── data.py
│   └── forecasting.py
├── tests/
│   ├── test_data.py
│   └── test_forecasting.py
├── scripts/
│   ├── doctor.py
│   └── run_local.sh
├── requirements.txt
├── Dockerfile
└── Makefile
```

## Quickstart (Local)
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python app.py
```
Open: http://localhost:8050

## One-command Local Run
```bash
bash scripts/run_local.sh
```

## Verify Environment
```bash
python scripts/doctor.py
# or
make doctor
```

## Run Tests
```bash
pytest -q
# or
make test
```

## Production Run
```bash
gunicorn --bind 0.0.0.0:8050 app:server
```

## Docker
```bash
docker build -t stock-dashboard .
docker run --rm -p 8050:8050 stock-dashboard
```

## Troubleshooting
If you see `ModuleNotFoundError` (for example `plotly`, `dash`, or `pandas`):
1. Activate your venv.
2. Install dependencies again: `pip install -r requirements.txt`.
3. Run diagnostics: `python scripts/doctor.py`.

If dependency install fails behind a corporate proxy, configure pip index/proxy first:
```bash
export PIP_INDEX_URL=<your-package-index>
# optional
export PIP_EXTRA_INDEX_URL=<fallback-index>
```

## Notes
- Forecasting module is intentionally lightweight and artifact-free (no missing model files).
- If you want a deep-learning LSTM later, add a training pipeline and swap the forecaster implementation.
