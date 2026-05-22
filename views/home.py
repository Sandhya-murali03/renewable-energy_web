import streamlit as st
import plotly.express as px
from utils import load_data

def render():
    st.title("🏡 Executive Overview")
    st.markdown("### High-Level AI-Driven Insights")
    
    df = load_data()
    if df is None:
        st.warning("Please generate or upload the dataset first.")
        return
        
    st.markdown("---")
    
    # KPIs
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("⚡ Total Generation (MW)", f"{df['Energy Generated (MW)'].sum():,.0f}")
    c2.metric("💰 Total Profit ($)", f"${df['Profit'].sum():,.0f}")
    c3.metric("🌱 CO2 Saved (Tons)", f"{df['CO2 Saved'].sum():,.0f}")
    c4.metric("⚙️ Global Avg Efficiency", f"{df['Efficiency (%)'].mean():.2f}%")
    
    st.markdown("---")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("⚡ Generation by Energy Source")
        bar_data = df.groupby("Energy Type")["Energy Generated (MW)"].sum().reset_index()
        fig_bar = px.bar(bar_data, x="Energy Type", y="Energy Generated (MW)", color="Energy Type", template="plotly_dark", color_discrete_sequence=px.colors.qualitative.Pastel)
        st.plotly_chart(fig_bar, use_container_width=True)
        
    with col2:
        st.subheader("💰 Profit Distribution")
        fig_pie = px.pie(df, names="Energy Type", values="Profit", template="plotly_dark", color_discrete_sequence=px.colors.qualitative.Set3)
        st.plotly_chart(fig_pie, use_container_width=True)
        
    col3, col4 = st.columns(2)
    
    with col3:
        st.subheader("📈 Monthly Generation Trend")
        df['Month_Year'] = df['Date'].dt.to_period('M').astype(str)
        line_data = df.groupby('Month_Year')["Energy Generated (MW)"].sum().reset_index()
        fig_line = px.line(line_data, x="Month_Year", y="Energy Generated (MW)", markers=True, template="plotly_dark")
        st.plotly_chart(fig_line, use_container_width=True)
        
    with col4:
        st.subheader("🍩 Overall Efficiency by Source")
        fig_donut = px.pie(df, names="Energy Type", values="Efficiency (%)", hole=0.5, template="plotly_dark", color_discrete_sequence=px.colors.qualitative.Prism)
        st.plotly_chart(fig_donut, use_container_width=True)
