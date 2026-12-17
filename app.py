import streamlit as st
from alpaca.data.historical import StockHistoricalDataClient
from alpaca.data.requests import StockLatestQuoteRequest
st.set_page_config(
    page_title="AI FLOW BOT",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 AI FLOW BOT")
st.subheader("AI Options Trading Dashboard")

st.success("PAPER TRADING MODE")

col1, col2, col3 = st.columns(3)

col1.metric("Simulated Balance", "$10,000")
col2.metric("Total Trades", "0")
col3.metric("Win Rate", "N/A")

st.divider()

st.header("Options Scanner")

stock = st.selectbox(
    "Choose a stock",
    ["TSLA", "NVDA", "AMD", "META", "MU", "SPY"]
)

st.write("Selected stock:", stock)

st.header("AI Trade Grader")

score = st.slider("Test trade score", 0, 100, 50)

st.metric("AI Score", f"{score}/100")

if score >= 80:
    st.success("High-scoring simulated setup")
elif score >= 60:
    st.warning("Moderate-scoring simulated setup")
else:
    st.info("Low-scoring simulated setup")

st.header("Trade History")
st.write("No trades yet.")
st.caption("All figures are demonstration data.") 
import streamlit as st
from alpaca.trading.client import TradingClient

try:
    api_key = st.secrets["ALPACA_API_KEY"]
    secret_key = st.secrets["ALPACA_SECRET_KEY"]

    trading_client = TradingClient(
        api_key,
        secret_key,
        paper=True
    )

    account = trading_client.get_account()

    st.success("Alpaca Paper Trading Connected!")
    st.write("Account status:", account.status)
    st.write("Buying power:", account.buying_power)

except Exception as e:
    st.error(f"Connection error: {e}")
    from alpaca.data.historical import StockHistoricalDataClient
from alpaca.data.requests import StockLatestQuoteRequest

st.subheader("📈 Live Market Data")

try:
    data_client = StockHistoricalDataClient(
        st.secrets["ALPACA_API_KEY"],
        st.secrets["ALPACA_SECRET_KEY"]
    )

    symbol = st.selectbox(
        "Choose a stock",
        ["AAPL", "TSLA", "NVDA", "MSFT", "AMZN"]
    )

    request = StockLatestQuoteRequest(
        symbol_or_symbols=symbol
    )

    quotes = data_client.get_stock_latest_quote(request)
    quote = quotes[symbol]

    st.metric("Bid Price", f"${quote.bid_price:.2f}")
    st.metric("Ask Price", f"${quote.ask_price:.2f}")

except Exception as e:
    st.error(f"Market data error: {e}")