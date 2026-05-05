import streamlit as st

def apply_theme():
    st.markdown("""
        <style>

        /* Sidebar only green */
        section[data-testid="stSidebar"] {
            background: linear-gradient(180deg, #1b5e20, #2e7d32);
        }

        section[data-testid="stSidebar"] * {
            color: white !important;
        }

        /* Main page stays white */
        .stApp {
            background-color: #ffffff;
        }

        /* Buttons */
        div.stButton > button {
            background-color: #1b5e20;
            color: white;
            border-radius: 10px;
            height: 45px;
            font-weight: bold;
            border: none;
        }

        div.stButton > button:hover {
            background-color: #2e7d32;
        }

        </style>
    """, unsafe_allow_html=True)