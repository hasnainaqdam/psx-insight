import streamlit as st
from modules.fetch_data import get_stock_prices, get_financials
from modules.ratios import calculate_ratios
from modules.charts import price_chart, ratios_chart

# ── Page Configuration ──────────────────────────────────
st.set_page_config(
    page_title="PSX Insight",
    page_icon="📊",
    layout="wide"
)

# ── Header ───────────────────────────────────────────────
st.title("📊 PSX Insight — Financial Analytics")
st.caption("Analyze any Pakistan Stock Exchange listed company")

# ── Sidebar: User Inputs ─────────────────────────────────
with st.sidebar:
    st.header("⚙️ Settings")
    ticker = st.text_input("Enter Ticker Symbol", value="OGDC.KA")
    period = st.selectbox("Time Period", ["1mo", "6mo", "1y", "3y", "5y"])
    analyze_btn = st.button("🔍 Analyze", use_container_width=True)

# ── Main Logic: runs when button is clicked ───────────────
if analyze_btn:
    with st.spinner("Fetching data..."):
        history = get_stock_prices(ticker, period)
        info, income, balance, cashflow = get_financials(ticker)

    # Company header
    col1, col2, col3 = st.columns(3)
    col1.metric("Company", info.get("longName", ticker))
    col2.metric("Sector", info.get("sector", "N/A"))
    col3.metric("Current Price",
        f"PKR {info.get('currentPrice', 'N/A')}")

    st.divider()

    # Charts side by side
    c1, c2 = st.columns(2)
    with c1:
        st.plotly_chart(price_chart(history, ticker), use_container_width=True)
    with c2:
        ratios = calculate_ratios(info, income, balance)
        st.plotly_chart(ratios_chart(ratios, ticker), use_container_width=True)

    # Raw ratios table
    st.subheader("📋 Key Financial Ratios")
    st.dataframe(ratios, use_container_width=True)