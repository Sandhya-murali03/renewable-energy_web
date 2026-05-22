import streamlit as st
import plotly.express as px
from utils import load_data
import time

def render():
    st.title("🎛️ Specific Dashboard & Monitoring")
    
    df = load_data()
    if df is None:
        st.warning("Data not found.")
        return

    # Filters
    st.sidebar.markdown("---")
    st.sidebar.subheader("Dashboard Filters")
    types = df["Energy Type"].unique().tolist()
    years = df["Year"].unique().tolist()
    states = df["Location"].unique().tolist()
    
    selected_types = st.sidebar.multiselect("Energy Type", types, default=types)
    selected_years = st.sidebar.multiselect("Year", years, default=years)
    selected_states = st.sidebar.multiselect("State", states, default=states)
    
    filtered_df = df[
        (df["Energy Type"].isin(selected_types)) &
        (df["Year"].isin(selected_years)) &
        (df["Location"].isin(selected_states))
    ]
    
    if "Plant Name" in filtered_df.columns:
        plants = filtered_df["Plant Name"].unique().tolist()
        selected_plants = st.sidebar.multiselect("Plant", plants, default=plants[:5])
        filtered_df = filtered_df[filtered_df["Plant Name"].isin(selected_plants)]

    if filtered_df.empty:
        st.warning("No data matches the selected filters.")
        return

    # Real Time System simulation (Alerts & Performance drops)
    st.subheader("🚨 Real-Time Event Simulation")
    recent_alerts = filtered_df[filtered_df["Alert Count"] > 0]
    if not recent_alerts.empty:
        sample_alert = recent_alerts.sample(1).iloc[0]
        st.error(f"⚠️ {sample_alert['Plant Name']} Alert! Efficiency dropped to {sample_alert['Efficiency (%)']}% with {sample_alert['Downtime Hours']} hours downtime.")
    else:
        st.success("✅ All systems operating normally. No alerts detected.")

    st.markdown("---")
    
    # Source-Specific Details
    st.subheader("📊 Source-Specific Insights")
    
    c1, c2 = st.columns(2)
    with c1:
        st.write("**Top Performing Plants**")
        top_plants = filtered_df.groupby("Plant Name")["Performance Score"].mean().sort_values(ascending=False).head(5).reset_index()
        fig1 = px.bar(top_plants, x="Performance Score", y="Plant Name", orientation='h', color="Performance Score", template="plotly_dark")
        st.plotly_chart(fig1, use_container_width=True)
    
    with c2:
        st.write("**Downtime Heatmap Analysis**")
        downtime_df = filtered_df.groupby(["Plant Name", "Year"])["Downtime Hours"].sum().reset_index()
        fig2 = px.density_heatmap(downtime_df, x="Year", y="Plant Name", z="Downtime Hours", color_continuous_scale="Viridis", template="plotly_dark")
        st.plotly_chart(fig2, use_container_width=True)
        
    st.markdown("---")
    st.write("**Failure Count / Alerts by Plant**")
    alert_df = filtered_df.groupby("Plant Name")["Alert Count"].sum().reset_index()
    fig3 = px.line(alert_df, x="Plant Name", y="Alert Count", markers=True, template="plotly_dark")
    st.plotly_chart(fig3, use_container_width=True)
