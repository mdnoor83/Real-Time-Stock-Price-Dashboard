# Project Breakdown: Real-Time Stock Price Dashboard

## What is currently in the repository

### 1) Minimal project documentation
- `README.md` has a one-line summary: this project aims to use an LSTM model for stock forecasting and an interactive Plotly Dash dashboard.

### 2) A Dash backend/app script (single Python file)
- File: `import yfinance as yf.py`
- Main responsibilities:
  - Downloads 1 year of daily stock data via Yahoo Finance.
  - Loads a pre-trained Keras model (`lstm_stock_model.h5`).
  - Scales close-price data with `MinMaxScaler`.
  - Predicts one next value from the last 60 timesteps.
  - Renders a Dash layout with ticker dropdown + auto-refresh interval + Plotly chart callback.

### 3) A standalone frontend prototype
- File: `Untitled-1.html`
- This is a static Tailwind-based mock dashboard with KPI cards, chart placeholder, watchlist, and explanation text.
- It is not connected to the Dash backend script.

## What's left / incomplete

### A) Basic runnability fixes
1. **Filename quality**
   - The Python app filename (`import yfinance as yf.py`) is unconventional and should be renamed (e.g., `app.py`) for tooling and maintenance.
2. **Missing import**
   - The callback uses `pd.Timedelta(...)` but `pandas as pd` is not imported.
3. **Missing tracked model artifact**
   - The app expects `lstm_stock_model.h5`, but this file is not in the repository.

### B) Packaging and developer setup
4. **No dependency manifest**
   - No `requirements.txt` / `pyproject.toml` for reproducible setup.
5. **No run instructions**
   - README does not include setup/run commands.

### C) Product integration gaps
6. **Backend and HTML prototype are disconnected**
   - `Untitled-1.html` appears to be a visual mock and is not wired into Dash routes or APIs.
7. **No API layer for forecast endpoint**
   - If the intent is a separate frontend, there is no explicit backend API contract.

### D) ML and data pipeline maturity
8. **No training pipeline in repo**
   - Only inference-time loading is present; no script/notebook for model training or versioning.
9. **Single-step prediction only**
   - Current logic predicts one next value from last 60 closes; no confidence intervals / multi-step horizon.
10. **No model/data validation checks**
   - No safeguards for failed downloads, insufficient sequence length, NaNs, or model drift.

### E) Engineering quality and release readiness
11. **No tests**
   - No unit/integration tests for data loading, preprocessing, callback behavior, or prediction utility.
12. **No lint/format/type tooling**
   - No configuration for formatting/linting/type-checking.
13. **No CI/CD**
   - No automated checks on push/PR.
14. **No deployment config**
   - No Dockerfile, Procfile, or hosting instructions for Dash app deployment.

## Suggested next milestones (priority order)
1. **Stabilize runtime**: rename app file, add missing imports, add dependency file, update README with run steps.
2. **Reproducibility**: add training script/notebook + model artifact management strategy.
3. **Quality baseline**: add tests and linting (at least smoke test for app startup + prediction function).
4. **UX integration**: choose one frontend path (Dash-only or separate frontend + API) and remove duplicate prototype ambiguity.
5. **Deployment**: add Docker + environment config + CI workflow.
