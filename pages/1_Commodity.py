import streamlit as st

# MUST BE FIRST
st.set_page_config(
    page_title="Step 1 - Commodity",
    page_icon="🌾",
    layout="wide"
)

from utils.theme import apply_theme
apply_theme()

import pandas as pd
from pathlib import Path

base_path = Path(r"C:\Users\WELCOME\Desktop\project")
df = pd.read_csv(base_path / "data" / "processed" / "dropdown_mapping.csv")

st.title("🌾 Step 1 : Commodity Selection")

commodity = st.selectbox("Commodity", sorted(df["Commodity"].astype(str).unique()))
variety = st.selectbox("Variety", sorted(df[df["Commodity"] == commodity]["Variety"].astype(str).unique()))
grade = st.selectbox("Grade", sorted(df[(df["Commodity"] == commodity) & (df["Variety"] == variety)]["Grade"].astype(str).unique()))

if st.button("➡️ Next"):
    st.session_state["commodity"] = commodity
    st.session_state["variety"] = variety
    st.session_state["grade"] = grade

    st.switch_page("pages/2_Location.py")