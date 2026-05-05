import streamlit as st
import pandas as pd
import joblib
from pathlib import Path
from utils.theme import apply_theme
from utils.session_check import validate_session

# ---------- MUST BE FIRST ----------
st.set_page_config(
    page_title="Prediction Result",
    page_icon="📊",
    layout="wide"
)

apply_theme()

# ---------- VALIDATE SESSION ----------
validate_session()

st.title("📊 Final Prediction Result")

base_path = Path(r"C:\Users\WELCOME\Desktop\project")

# ---------- LOAD MODELS ----------
model = joblib.load(base_path / "models" / "xgb_model.pkl")
features = joblib.load(base_path / "models" / "feature_names.pkl")
encoders = joblib.load(base_path / "models" / "encoders.pkl")

# ---------- ENCODE INPUT ----------
try:
    input_data = {
        "State": encoders["State"].transform([st.session_state["state"]])[0],
        "District": encoders["District"].transform([st.session_state["district"]])[0],
        "Market": encoders["Market"].transform([st.session_state["market"]])[0],
        "Commodity": encoders["Commodity"].transform([st.session_state["commodity"]])[0],
        "Variety": encoders["Variety"].transform([st.session_state["variety"]])[0],
        "Grade": encoders["Grade"].transform([st.session_state["grade"]])[0],
        "Month": st.session_state["target_date"].month,
        "DayOfWeek": st.session_state["target_date"].weekday(),
        "Arrival Quantity": st.session_state["arrival"],
        "PRECTOTCORR": st.session_state["rainfall"],
        "T2M_MAX": st.session_state["temp"],
        "price_lag_1": st.session_state["price_lag1"],
        "price_lag_7": st.session_state["price_lag7"]
    }

    df = pd.DataFrame([input_data])[features]

    prediction = model.predict(df)[0]

    # ---------- OUTPUT ONLY ----------
    st.success(f"🌾 Predicted Modal Price: ₹{prediction:,.2f}")

    st.markdown("---")

    st.info(f"""
    **Commodity:** {st.session_state['commodity']}  
    **Market:** {st.session_state['market']}  
    **State:** {st.session_state['state']}  
    **District:** {st.session_state['district']}  
    """)

    st.markdown("### 📊 Lag Features Used")
    st.write(f"Yesterday Price: ₹{st.session_state['price_lag1']:,.2f}")
    st.write(f"7 Days Ago Price: ₹{st.session_state['price_lag7']:,.2f}")

except Exception as e:
    st.error(f"Prediction Error: {e}")