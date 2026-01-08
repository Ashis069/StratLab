import streamlit as st
import plotly.graph_objects as go

from analytics_builder import build_analytics_dataframe

from api_client import TimeSeriesAPIClient


from signals import (
    generate_ma_crossover_signals,
    generate_momentum_signals,
    combine_signals
)

from backtest import (
    compute_positions,
    compute_strategy_returns,
    compute_performance_metrics
)

from Visualization import (
    plot_price_with_moving_averages,
    plot_cumulative_returns,
    plot_returns,
    plot_rolling_volatility,
    plot_ma_crossover
)



# ---------------------------
# Page config
# ---------------------------


st.set_page_config(
    page_title="Market Strategy Dashboard",
    layout="wide"
)


st.title("📈 Market Strategy Dashboard")

# ---------------------------
# Sidebar
# ---------------------------

st.sidebar.header("parameters")

asset = st.sidebar.selectbox(
    "Asset",
    ["bitcoin","ethereum"],

)

currency = st.sidebar.selectbox(
    "Currency",
    ["usd", "inr"]

)

days = st.sidebar.slider(
    "Lookback Days",
    min_value = 7,
    max_value = 90,
    value = 30

)

short_ma = st.sidebar.slider(
    "Short MA Window",
    min_value=3,
    max_value=15,
    value=5
)

long_ma = st.sidebar.slider(
    "Long Ma Window",
    min_value = 10,
    max_value = 40,
    value = 20

)

momentum_window = st.sidebar.slider(
    "Momentum Window",
    min_value=2,
    max_value=30,
    value=7
)

enable_strategy = st.sidebar.checkbox(
    "Enable Trading Strategy",
    value=True
)


# ---------------------------
# Data pipeline
# ---------------------------


with st.spinner("Fetching and processing ..."):
    client = TimeSeriesAPIClient(
        asset_id = asset,
        currency = currency,
        days = days
        )
    
    df = build_analytics_dataframe(
        client=client,
        short_window=short_ma,
        long_window=long_ma,
        momentum_window = momentum_window
    )


# ---------------------------
# Signals & Backtest
# ---------------------------


if enable_strategy:
    df = generate_ma_crossover_signals(df)
    df = generate_momentum_signals(df)
    df = combine_signals(df)

    df = compute_positions(df)
    df = compute_strategy_returns(df)

    metrics = compute_performance_metrics(df)

    buy_hold_return = (df["price"].iloc[-1] / df["price"].iloc[0]) - 1



# ---------------------------
# Visualizations
# ---------------------------

st.subheader("📊 Price & Trend")

fig = go.Figure()

# Price
fig.add_trace(go.Scatter(
    x=df["timestamps"],
    y=df["price"],
    name="Price",
    line=dict(width=2)
))

# Moving Averages
fig.add_trace(go.Scatter(
    x=df["timestamps"],
    y=df["ma_fast"],
    name="Fast MA"
))

fig.add_trace(go.Scatter(
    x=df["timestamps"],
    y=df["ma_slow"],
    name="Slow MA"
))

# Buy markers
if enable_strategy and "final_signal" in df.columns:
    buy_df = df[df["final_signal"] == 1]
    sell_df = df[df["final_signal"] == -1]

    fig.add_trace(go.Scatter(
        x=buy_df["timestamps"],
        y=buy_df["price"],
        mode="markers",
        marker=dict(symbol="triangle-up", size=12),
        name="BUY"
    ))

    fig.add_trace(go.Scatter(
        x=sell_df["timestamps"],
        y=sell_df["price"],
        mode="markers",
        marker=dict(symbol="triangle-down", size=12),
        name="SELL"
    ))





st.plotly_chart(fig, use_container_width=True)

st.subheader("📉 Returns")

st.line_chart(
    df.set_index("timestamps")[["daily_return", "cumulative_returns"]]
)

st.subheader("⚠️ Risk")

st.line_chart(
    df.set_index("timestamps")[["volatility_7"]]
)

# ---------------------------
# Strategy Metrics
# ---------------------------

if enable_strategy:
    st.subheader("🧪 Strategy Performance")

    col1, col2, col3  , col4= st.columns(4)

    col1.metric(
        "Total Return",
        f"{metrics['total_return']:.2%}"
    )

    col2.metric(
        "Max Drawdown",
        f"{metrics['max_drawdown']:.2%}"
    )

    col3.metric(
        "Sharpe Ratio",
        f"{metrics['sharpe_ratio']:.2f}"
    )

    col4.metric(
        "Buy & Hold Return", 
        f"{buy_hold_return:.2%}"
    )
    

# ---------------------------
# Downlode Data
# ---------------------------
st.subheader("⬇️ Download Data")

csv = df.to_csv(index=False).encode("utf-8")

st.download_button(
    "Download Analytics CSV",
    data=csv,
    file_name="market_strategy_data.csv",
    mime="text/csv"
)

