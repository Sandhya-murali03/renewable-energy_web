import streamlit as st
import pandas as pd
import os

# -----------------------------
# Global Styling
# -----------------------------
def apply_custom_styles():
    st.markdown("""
    <style>

    /* Main App Background */
    .stApp {
        background: linear-gradient(135deg, #0d1b2a, #1b263b, #415a77);
        color: #e0e1dd;
    }

    /* Sidebar Styling */
    [data-testid="stSidebar"] {
        background-color: #0d1b2a !important;
        border-right: 1px solid #1b263b;
    }

    /* Sidebar Text */
    [data-testid="stSidebar"] * {
        color: #e0e1dd !important;
    }

    /* Metric Values */
    div[data-testid="stMetricValue"] {
        color: #00d2ff !important;
        font-size: 2rem !important;
        font-weight: 800 !important;
    }

    /* Metric Labels */
    div[data-testid="stMetricLabel"] {
        color: #e0e1dd !important;
        font-size: 1rem !important;
        font-weight: 500 !important;
    }

    /* Headers */
    h1, h2, h3 {
        color: #ffffff !important;
    }

    </style>
    """, unsafe_allow_html=True)


# -----------------------------
# Load Dataset
# -----------------------------
@st.cache_data
def load_data():

    # Get current folder path
    base_path = os.path.dirname(__file__)

    # Dataset path
    file_path = os.path.join(base_path, "renewable_data.csv")

    # Check file exists
    if os.path.exists(file_path):

        df = pd.read_csv(file_path)

        # Convert Date column if exists
        if "Date" in df.columns:
            df["Date"] = pd.to_datetime(df["Date"])

        return df

    else:
        st.error("❌ renewable_data.csv file not found.")
        st.info("Make sure renewable_data.csv is inside the RenewableEnergyProject folder.")
        return None