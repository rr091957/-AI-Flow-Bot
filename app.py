
import streamlit as st
import pandas as pd
from datetime import datetime, timedelta, timezone

from alpaca.trading.client import TradingClient
from alpaca.data.historical import StockHistoricalDataClient
from alpaca.data.requests import StockLatestQuoteRequest, StockBarsRequest
from alpaca.data.timeframe import TimeFrame

st.set_page_config(
    page_title="AI FLOW BOT",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 AI FLOW BOT")
st.subheader("2–5 Day Swing Trading Dashboard")
st.success("PAPER TRADING MODE — NO LIVE ORDERS")

# Connect to Alpaca
try:
    api_key = st.secrets["ALPACA_API_KEY"]
    secret_key = st.secrets["ALPACA_SECRET_KEY"]

    trading_client = TradingClient(
        api_key, secret_key, paper=True
    )

    account = trading_client.get_account()

    st.success("Alpaca Paper Trading Connected")
    st.write("Account status:", account.status)
    st.write("Buying power:", account.buying_power)

except Exception as e:
    st.error(f"Account connection error: {e}")

st.divider()

# Select stock
st.header("📈 Stock Scanner")

symbol = st.selectbox(
    "Choose a stock",
    ["SPY", "TSLA", "NVDA", "AMD", "META", "MU", "AAPL", "MSFT"]
)

# Retrieve market data and analyze trend
try:
    data_client = StockHistoricalDataClient(
        api_key, secret_key
    )

    quote_request = StockLatestQuoteRequest(
        symbol_or_symbols=symbol
    )

    quotes = data_client.get_stock_latest_quote(quote_request)
    quote = quotes[symbol]

    st.subheader("Latest Quote")
    col1, col2 = st.columns(2)
    col1.metric("Bid", f"${quote.bid_price:.2f}")
    col2.metric("Ask", f"${quote.ask_price:.2f}")

    bars_request = StockBarsRequest(
        symbol_or_symbols=symbol,
        timeframe=TimeFrame.Day,
        start=datetime.now(timezone.utc) - timedelta(days=60)
    )

    bars = data_client.get_stock_bars(bars_request)
    history = bars.df

    if isinstance(history.index, pd.MultiIndex):
        history = history.xs(symbol, level=0)

    history = history.sort_index()
    close = history["close"]

    if len(close) < 20:
        st.warning("Not enough historical data to analyze this stock.")
    else:
        sma10 = close.rolling(10).mean().iloc[-1]
        sma20 = close.rolling(20).mean().iloc[-1]
        current = close.iloc[-1]
        previous = close.iloc[-6]
        momentum = (current - previous) / previous * 100

        st.divider()
        st.header("🧠 Swing Trade Signal")

        col1, col2, col3 = st.columns(3)
        col1.metric("Latest Daily Close", f"${current:.2f}")
        col2.metric("10-Day Average", f"${sma10:.2f}")
        col3.metric("20-Day Average", f"${sma20:.2f}")

        st.metric("5-Day Price Change", f"{momentum:.2f}%")

        if current > sma10 > sma20 and momentum > 0:
            signal = "BUY WATCH"
            st.success("BUY WATCH — Trend is positive.")
        elif current < sma10 < sma20 and momentum < 0:
            signal = "SELL / AVOID WATCH"
            st.error("SELL / AVOID WATCH — Trend is negative.")
        else:
            signal = "HOLD"
            st.info("HOLD — No clear trend.")

        st.subheader("Illustrative Risk Levels")
        st.write("Signal:", signal)
        st.write(f"Reference price: ${current:.2f}")
        st.write(f"Example stop level (3% below): ${current * 0.97:.2f}")
        st.write(f"Example target level (6% above): ${current * 1.06:.2f}")

        st.caption(
            "Educational stock-trend signals only. "
            "These are not AI predictions or options recommendations. "
            "Risk levels are examples, not personalized trade instructions."
        )

except Exception as e:
    st.error(f"Market data or analysis error: {e}")

st.divider()
st.header("📋 Trade History")
st.write("No paper trades recorded yet.")

st.caption(
    "FLOW BOT is currently an experimental analysis dashboard. "
    "It does not place trades."
)

st.divider()
st.header("🧪 Strategy Backtest")

st.write("Testing the 10-day and 20-day moving average strategy.")

if st.button("Run Backtest"):
    try:
        prices = close.dropna()

        fast_average = prices.rolling(10).mean()
        slow_average = prices.rolling(20).mean()

        signals = (fast_average > slow_average).astype(int)

        daily_returns = prices.pct_change()

        strategy_returns = signals.shift(1) * daily_returns

        strategy_returns = strategy_returns.dropna()

        total_return = (
            (1 + strategy_returns).prod() - 1
        ) * 100

        buy_hold_return = (
            (prices.iloc[-1] / prices.iloc[0]) - 1
        ) * 100

        st.metric(
            "Strategy Historical Return",
            f"{total_return:.2f}%"
        )

        st.metric(
            "Buy and Hold Return",
            f"{buy_hold_return:.2f}%"
        )

        st.caption(
            "Historical simulation only. Results exclude fees, "
            "slippage, taxes, and options pricing. Past performance "
            "does not predict future results."
        )

    except Exception as e:
        st.error(f"Backtest error: {e}")
