import streamlit as st

def validate_session():
    required = [
        "commodity",
        "variety",
        "grade",
        "state",
        "district",
        "market",
        "arrival",
        "rainfall",
        "temp",
        "price_lag1",
        "price_lag7",
        "target_date"
    ]

    missing = [k for k in required if k not in st.session_state]

    if missing:
        st.error("❌ Please complete all steps (1 → 2 → 3) before viewing results.")
        st.stop()