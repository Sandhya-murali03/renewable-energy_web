import streamlit as st
import plotly.express as px
from utils import load_data

def render():
    st.title("⚖️ Resource Comparison")
    st.markdown("### Evaluate and Compare Source Effectiveness")
    
    df = load_data()
    if df is None:
        st.warning("Data not available.")
        return
        
    st.markdown("---")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("⚙️ Efficiency Comparison")
        eff_df = df.groupby("Energy Type")["Efficiency (%)"].mean().reset_index()
        fig1 = px.bar(eff_df, x="Energy Type", y="Efficiency (%)", color="Energy Type", template="plotly_dark")
        st.plotly_chart(fig1, use_container_width=True)
        
    with col2:
        st.subheader("💰 Revenue Comparison")
        rev_df = df.groupby("Energy Type")["Revenue"].sum().reset_index()
        fig2 = px.pie(rev_df, names="Energy Type", values="Revenue", hole=0.3, template="plotly_dark")
        st.plotly_chart(fig2, use_container_width=True)
        
    col3, col4 = st.columns(2)
    
    with col3:
        st.subheader("🏆 Average Performance Score")
        perf_df = df.groupby("Energy Type")["Performance Score"].mean().reset_index()
        fig3 = px.bar(perf_df, x="Energy Type", y="Performance Score", color="Energy Type", template="plotly_dark")
        st.plotly_chart(fig3, use_container_width=True)
        
    with col4:
        st.subheader("⚖️ Cost vs Generation (Scatter)")
        fig4 = px.scatter(df, x="Operational Cost", y="Energy Generated (MW)", color="Energy Type", size="Installed Capacity (MW)", hover_data=["Plant Name"], template="plotly_dark")
        st.plotly_chart(fig4, use_container_width=True)
