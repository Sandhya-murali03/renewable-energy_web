import streamlit as st
import pandas as pd
from utils import load_data

def render():
    st.title("📁 Dataset Management")
    st.markdown("### Upload, Preview, and Export Data")
    
    st.markdown("---")
    
    st.subheader("Upload Custom Dataset")
    uploaded_file = st.file_uploader("Upload an Excel or CSV file", type=["csv", "xlsx"])
    
    if uploaded_file is not None:
        try:
            if uploaded_file.name.endswith('.csv'):
                temp_df = pd.read_csv(uploaded_file)
            else:
                temp_df = pd.read_excel(uploaded_file)
            st.success("File uploaded successfully! (Note: This is a preview, to affect the dashboard, replace `renewable_data.csv` locally).")
            st.dataframe(temp_df.head(50))
        except Exception as e:
            st.error(f"Error loading file: {e}")
            
    st.markdown("---")
    
    st.subheader("Current Dataset Preview")
    df = load_data()
    
    if df is not None:
        st.dataframe(df, use_container_width=True)
        
        c1, c2 = st.columns(2)
        with c1:
            csv = df.to_csv(index=False).encode('utf-8')
            st.download_button(
                label="📥 Download Data as CSV",
                data=csv,
                file_name="renewable_data_export.csv",
                mime="text/csv",
            )
    else:
        st.warning("No base data found. Please run the data generator.")
