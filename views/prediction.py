import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
from utils import load_data
from sklearn.linear_model import LinearRegression

def render():
    st.title("🔮 Predictive Analytics Module")
    st.markdown("### AI-Powered Future Projections")
    
    df = load_data()
    if df is None:
        st.warning("Data not available.")
        return
        
    st.markdown("---")
    
    st.subheader("📈 Future Energy Generation & Revenue")
    
    # Train simple LR models for forecasting
    # Prepare data based on Days from minimum date
    df = df.sort_values(by="Date").copy()
    df["Days_Since_Start"] = (df["Date"] - df["Date"].min()).dt.days
    
    energy_types = df["Energy Type"].unique()
    
    target_metric = st.selectbox("Select Metric to Forecast", ["Energy Generated (MW)", "Revenue", "Downtime Hours"])
    forecast_days = st.slider("Forecast Period (Days into the future)", 30, 365, 180)
    
    fig = px.scatter(title=f"{target_metric} Forecast", template="plotly_dark")
    
    best_growth = -np.inf
    recommended_resource = ""
    
    for e_type in energy_types:
        type_df = df[df["Energy Type"] == e_type]
        if type_df.empty: continue
            
        # Daily Aggregation
        daily_df = type_df.groupby("Days_Since_Start")[target_metric].sum().reset_index()
        
        X = daily_df[["Days_Since_Start"]]
        y = daily_df[target_metric]
        
        model = LinearRegression()
        model.fit(X, y)
        
        # Predict future
        last_day = daily_df["Days_Since_Start"].max()
        future_X = np.arange(last_day + 1, last_day + forecast_days + 1).reshape(-1, 1)
        future_y = model.predict(future_X)
        
        # Determine best resource based on slope
        slope = model.coef_[0]
        if target_metric != "Downtime Hours":
            if slope > best_growth:
                best_growth = slope
                recommended_resource = e_type
        else:
            if -slope > best_growth: # For downtime, negative slope is better
                best_growth = -slope
                recommended_resource = e_type
                
        # To plot we reconstruct Dates
        base_date = df["Date"].min()
        future_dates = [base_date + pd.Timedelta(days=int(d)) for d in future_X.flatten()]
        
        fig.add_scatter(x=future_dates, y=future_y, mode='lines', name=f"{e_type} Forecast")

    st.plotly_chart(fig, use_container_width=True)
    
    st.markdown("---")
    st.success(f"💡 **AI Recommendation**: Based on the forecasted trends for {target_metric}, **{recommended_resource} Energy is best for future investment/optimization.**")
