import streamlit as st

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