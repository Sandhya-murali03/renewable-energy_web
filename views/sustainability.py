import streamlit as st
import plotly.express as px
from utils import load_data
import pandas as pd

def render():
    st.title("🌍 Sustainability Intelligence")
    st.markdown("### Monitor Ecological Impact and Green Goals")
    
    df = load_data()
    if df is None:
        st.warning("Data not available.")
        return
        
    st.markdown("---")
    
    col1, col2, col3 = st.columns(3)
    
    total_co2 = df['CO2 Saved'].sum()
    avg_green_score = df['Efficiency (%)'].mean() * 0.8 + 20 # Arbitrary logic for green score
    
    best_sustainable = df.groupby('Energy Type')['CO2 Saved'].sum().idxmax()
    
    col1.metric("☁️ Total CO2 Reduction", f"{total_co2:,.0f} Tons")
    col2.metric("🌱 Average Green Score", f"{avg_green_score:.1f}/100")
    col3.metric("🏆 Best Sustainable Resource", best_sustainable)
    
    st.markdown("---")
    st.subheader("📊 CO2 Saved by Resource and Location")
    
    fig = px.treemap(df, path=['Location', 'Energy Type'], values='CO2 Saved', color='CO2 Saved', color_continuous_scale='Greens', template='plotly_dark')
    st.plotly_chart(fig, use_container_width=True)
    
    st.subheader("📋 Sustainability Ranking")
    ranking = df.groupby('Plant Name').agg(
        Total_CO2_Saved=('CO2 Saved', 'sum'),
        Avg_Efficiency=('Efficiency (%)', 'mean')
    ).reset_index()
    
    ranking['Sustainability_Score'] = ranking['Total_CO2_Saved'] * 0.6 + ranking['Avg_Efficiency'] * 10
    ranking = ranking.sort_values(by='Sustainability_Score', ascending=False)
    ranking['Rank'] = range(1, len(ranking) + 1)
    
    st.dataframe(ranking[['Rank', 'Plant Name', 'Total_CO2_Saved', 'Sustainability_Score']].set_index('Rank'), use_container_width=True)
