import streamlit as st

# MUST BE FIRST
st.set_page_config(
    page_title="Step 2 - Location",
    page_icon="📍",
    layout="wide"
)

from utils.theme import apply_theme
apply_theme()

import pandas as pd
from pathlib import Path

if "commodity" not in st.session_state:
    st.warning("Please complete Step 1 first.")
    st.stop()

base_path = Path(r"C:\Users\WELCOME\Desktop\project")
df = pd.read_csv(base_path / "data" / "processed" / "dropdown_mapping.csv")

st.title("📍 Step 2 : Location")

state = st.selectbox("State", sorted(df["State"].astype(str).unique()))

district = st.selectbox(
    "District",
    sorted(df[df["State"] == state]["District"].astype(str).unique())
)

market = st.selectbox(
    "Market",
    sorted(df[(df["State"] == state) & (df["District"] == district)]["Market"].astype(str).unique())
)

if st.button("➡️ Next"):
    st.session_state["state"] = state
    st.session_state["district"] = district
    st.session_state["market"] = market

    st.switch_page("pages/3_Inputs.py")