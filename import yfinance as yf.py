import yfinance as yf
import numpy as np
import plotly.graph_objects as go
from dash import Dash, dcc, html, Input, Output
from tensorflow.keras.models import load_model
from sklearn.preprocessing import MinMaxScaler

app = Dash(__name__)

model = load_model("lstm_stock_model.h5")
scaler = MinMaxScaler()

def get_stock_data(ticker="AAPL"):
    data = yf.download(ticker, period="1y", interval="1d")
    return data

def predict_future(df):
    close_prices = df["Close"].values.reshape(-1, 1)
    scaled = scaler.fit_transform(close_prices)

    last_60 = scaled[-60:]
    X = np.array([last_60])
    pred_scaled = model.predict(X)[0][0]
    pred_price = scaler.inverse_transform([[pred_scaled]])[0][0]

    return pred_price

app.layout = html.Div([
    html.H1("Real-Time Stock Price Forecast Dashboard",
            style={"textAlign": "center"}),

    dcc.Dropdown(
        id="ticker",
        options=[{"label": s, "value": s} for s in
                 ["AAPL", "TSLA", "GOOGL", "MSFT", "AMZN"]],
        value="AAPL",
        clearable=False,
        style={"width": "300px", "margin": "auto"}
    ),

    dcc.Graph(id="price_chart"),

    dcc.Interval(id="update", interval=30*1000, n_intervals=0)
])

@app.callback(
    Output("price_chart", "figure"),
    [Input("ticker", "value"), Input("update", "n_intervals")]
)
def update_chart(ticker, _):

    df = get_stock_data(ticker)
    pred_price = predict_future(df)

    fig = go.Figure()
    
    fig.add_trace(go.Scatter(
        x=df.index, y=df["Close"],
        name="Actual Price", line=dict(color="rgba(0,90,255,0.9)")
    ))
    
    fig.add_trace(go.Scatter(
        x=[df.index[-1], df.index[-1] + pd.Timedelta(days=1)],
        y=[df["Close"].iloc[-1], pred_price],
        name="LSTM Prediction",
        line=dict(color="rgba(255,0,120,0.9)", dash="dash")
    ))

    fig.update_layout(
        template="plotly_white",
        title=f"{ticker} Price & LSTM Forecast",
        xaxis_title="Date",
        yaxis_title="Price",
    )

    return fig

if __name__ == "__main__":
    app.run_server(debug=True)
