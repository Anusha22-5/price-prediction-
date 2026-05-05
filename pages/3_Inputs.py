import streamlit as st
import pandas as pd
from pathlib import Path
from datetime import datetime, timedelta

st.set_page_config(page_title="Step 3 - Inputs", page_icon="📝", layout="wide")


# ---------- CHECK ----------
required = ["commodity", "variety", "grade", "state", "district", "market"]

if not all(k in st.session_state for k in required):
    st.warning("Please complete Step 1 and Step 2 first.")
    st.stop()

base_path = Path(r"C:\Users\WELCOME\Desktop\project")

df = pd.read_csv(base_path / "data" / "raw" / "master_agri_data_2021_2025.csv")
df.columns = df.columns.str.strip()
df["Date"] = pd.to_datetime(df["Date"], errors="coerce")

# ---------- CLEAN FUNCTION ----------
def clean(x):
    return str(x).strip().lower()

for col in ["Commodity", "Variety", "Grade", "State", "District", "Market"]:
    df[col] = df[col].apply(clean)

commodity = clean(st.session_state["commodity"])
variety = clean(st.session_state["variety"])
grade = clean(st.session_state["grade"])
state = clean(st.session_state["state"])
district = clean(st.session_state["district"])
market = clean(st.session_state["market"])

# ---------- RELAXED MATCHING (IMPORTANT FIX) ----------
filtered = df[
    (df["Commodity"] == commodity) &
    (df["State"] == state) &
    (df["District"] == district)
]

# fallback levels
if filtered.empty:
    filtered = df[df["Commodity"] == commodity]

if filtered.empty:
    st.error("No matching data even after fallback.")
    st.stop()

filtered = filtered.sort_values("Date")

st.title("📝 Step 3 : Inputs")

# ---------- DATE ----------
target_date = st.date_input(
    "Prediction Date",
    datetime.now() + timedelta(days=1)
)

target_date = pd.to_datetime(target_date)

# ---------- LAG FUNCTION ----------
def get_price(before_date):
    temp = filtered[filtered["Date"] < before_date]

    if len(temp) > 0:
        return float(temp.iloc[-1]["Modal Price"])
    return float(filtered["Modal Price"].median())

lag1 = get_price(target_date - pd.Timedelta(days=1))
lag7 = get_price(target_date - pd.Timedelta(days=7))

# ---------- INPUTS ----------
arrival = st.number_input(
    "Arrival Quantity",
    value=float(filtered.iloc[-1]["Arrival Quantity"]) if not filtered.empty else 10.0
)

rain = st.number_input("Rainfall", value=0.0)
temp = st.slider("Temperature", 10, 50, 28)

# ---------- OUTPUT ----------
st.markdown("---")

st.success(f"Yesterday Price: ₹{lag1:,.2f}")
st.success(f"7 Days Ago Price: ₹{lag7:,.2f}")

st.info(f"Using {len(filtered)} records")

# ---------- NEXT ----------
if st.button("➡️ Predict"):
    st.session_state["arrival"] = arrival
    st.session_state["rainfall"] = rain
    st.session_state["temp"] = temp
    st.session_state["price_lag1"] = lag1
    st.session_state["price_lag7"] = lag7
    st.session_state["target_date"] = target_date

    st.switch_page("pages/4_Result.py")