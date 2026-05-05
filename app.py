import streamlit as st
from utils.theme import apply_theme
import pandas as pd
from pathlib import Path

# ---------- PAGE CONFIG ----------
st.set_page_config(
    page_title="Agri Price Prediction",
    page_icon="🌾",
    layout="wide"
)

apply_theme()

st.title("🌾 Agri-Horticultural Commodity Price Prediction System")
st.markdown("### Smart Forecasting using Machine Learning")

# ---------- LOAD DATA ----------
base_path = Path(r"C:\Users\WELCOME\Desktop\project")
df = pd.read_csv(base_path / "data" / "raw" / "master_agri_data_2021_2025.csv")

# ---------- COUNTS ----------
crop_count = 7   # fixed because your project uses 7 crops
state_count = df["State"].nunique()
market_count = df["Market"].nunique()

# ---------- DASHBOARD ----------
col1, col2, col3 = st.columns(3)

col1.metric("🌾 Crops", crop_count)
col2.metric("🏛 States", state_count)
col3.metric("🏪 Markets", market_count)

st.markdown("---")

st.write("Predict agricultural commodity prices using historical market data, lag features, and machine learning.")

if st.button("🚀 Start Prediction"):
    st.switch_page("pages/1_Commodity.py")