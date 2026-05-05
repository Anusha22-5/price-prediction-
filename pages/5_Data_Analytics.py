import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path
from utils.theme import apply_theme

# ---------- PAGE CONFIG ----------
st.set_page_config(
    page_title="Data Analytics",
    page_icon="📊",
    layout="wide"
)

apply_theme()

st.title("📊 Agricultural Data Analytics Dashboard")

# ---------- LOAD DATA ----------
base_path = Path(r"C:\Users\WELCOME\Desktop\project")
df = pd.read_csv(base_path / "data" / "raw" / "master_agri_data_2021_2025.csv")

df.columns = df.columns.str.strip()
df["Date"] = pd.to_datetime(df["Date"], errors="coerce")

# ---------- CLEAN ----------
for col in ["Commodity", "Market", "State", "District"]:
    df[col] = df[col].astype(str).str.strip()

# ---------- SIDEBAR FILTER ----------
st.sidebar.header("📌 Filters")

commodity = st.sidebar.selectbox(
    "Select Commodity",
    sorted(df["Commodity"].dropna().unique())
)

state = st.sidebar.selectbox(
    "Select State",
    sorted(df[df["Commodity"] == commodity]["State"].dropna().unique())
)

market = st.sidebar.selectbox(
    "Select Market",
    sorted(df[(df["Commodity"] == commodity) & (df["State"] == state)]["Market"].dropna().unique())
)

# ---------- FILTER DATA ----------
filtered = df[
    (df["Commodity"] == commodity) &
    (df["State"] == state) &
    (df["Market"] == market)
].copy()

if filtered.empty:
    st.error("No data available for selection")
    st.stop()

# ---------- 1. PRICE TREND ----------
st.subheader("📈 Price Trend Over Time")

trend = filtered.groupby("Date")["Modal Price"].mean().reset_index()

fig1 = px.line(
    trend,
    x="Date",
    y="Modal Price",
    title="Price Trend",
    markers=True
)

st.plotly_chart(fig1, use_container_width=True)

# ---------- 2. MONTHLY SEASONALITY ----------
st.subheader("📅 Monthly Price Seasonality")

filtered["Month"] = filtered["Date"].dt.month

monthly = filtered.groupby("Month")["Modal Price"].mean().reset_index()

fig2 = px.bar(
    monthly,
    x="Month",
    y="Modal Price",
    title="Monthly Average Price"
)

st.plotly_chart(fig2, use_container_width=True)

# ---------- 3. TOP MARKETS ----------
st.subheader("🏪 Top Markets by Price")

top_markets = df[df["Commodity"] == commodity].groupby("Market")["Modal Price"].mean().reset_index()
top_markets = top_markets.sort_values("Modal Price", ascending=False).head(10)

fig3 = px.bar(
    top_markets,
    x="Market",
    y="Modal Price",
    title="Top 10 Markets"
)

st.plotly_chart(fig3, use_container_width=True)



# ---------- FOOTER ----------
st.markdown("---")
st.caption("Agricultural Price Analytics Dashboard | Streamlit + Plotly")