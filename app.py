from __future__ import annotations

import plotly.graph_objects as go
from dash import Dash, Input, Output, dcc, html

from src.stock_dashboard.data import fetch_stock_data, next_business_day
from src.stock_dashboard.forecasting import Forecaster


TICKERS = ["AAPL", "MSFT", "GOOGL", "AMZN", "TSLA", "NVDA", "META"]
forecaster = Forecaster(lookback=60)

app = Dash(__name__)
server = app.server

app.layout = html.Div(
    [
        html.H1("Real-Time Stock Price Forecast Dashboard", style={"textAlign": "center"}),
        html.P(
            "Live Yahoo Finance prices + lightweight AI forecast updated every 30 seconds.",
            style={"textAlign": "center", "color": "#555"},
        ),
        dcc.Dropdown(
            id="ticker",
            options=[{"label": t, "value": t} for t in TICKERS],
            value="AAPL",
            clearable=False,
            style={"width": "320px", "margin": "0 auto 12px auto"},
        ),
        html.Div(id="kpi", style={"textAlign": "center", "marginBottom": "12px", "fontWeight": "bold"}),
        dcc.Graph(id="price_chart"),
        html.Div(id="error_message", style={"textAlign": "center", "color": "crimson", "marginTop": "8px"}),
        dcc.Interval(id="update", interval=30 * 1000, n_intervals=0),
    ],
    style={"maxWidth": "1100px", "margin": "0 auto", "padding": "16px"},
)


@app.callback(
    Output("price_chart", "figure"),
    Output("kpi", "children"),
    Output("error_message", "children"),
    Input("ticker", "value"),
    Input("update", "n_intervals"),
)
def update_chart(ticker: str, _: int):
    try:
        df = fetch_stock_data(ticker=ticker, period="1y", interval="1d")
        pred_price = forecaster.predict_next_close(df["Close"])

        next_day = next_business_day(df.index[-1])
        last_price = float(df["Close"].iloc[-1])
        move_pct = ((pred_price / last_price) - 1) * 100

        fig = go.Figure()
        fig.add_trace(
            go.Scatter(
                x=df.index,
                y=df["Close"],
                name="Actual Close",
                line={"color": "#005AFF", "width": 2},
            )
        )
        fig.add_trace(
            go.Scatter(
                x=[df.index[-1], next_day],
                y=[last_price, pred_price],
                name="Forecast",
                line={"color": "#FF0078", "width": 2, "dash": "dash"},
                mode="lines+markers",
            )
        )

        fig.update_layout(
            template="plotly_white",
            title=f"{ticker} Price and Next-Day Forecast",
            xaxis_title="Date",
            yaxis_title="Price (USD)",
            legend={"orientation": "h", "y": 1.02, "x": 0},
            margin={"l": 40, "r": 20, "t": 60, "b": 40},
        )

        kpi = (
            f"Latest Close: ${last_price:,.2f} | "
            f"Forecast (next business day): ${pred_price:,.2f} ({move_pct:+.2f}%)"
        )
        return fig, kpi, ""
    except Exception as exc:  # Dash callback error handling
        empty = go.Figure()
        empty.update_layout(template="plotly_white", title="Data unavailable")
        return empty, "", f"Unable to update {ticker}: {exc}"


if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=8050)
