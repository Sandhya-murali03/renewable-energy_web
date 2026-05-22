import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
from sklearn.linear_model import LinearRegression

# Page Config
st.set_page_config(
    page_title="Renewable Energy Dashboard",
    layout="wide"
)

# Gradient Background
st.markdown("""
<style>
.stApp {
background: linear-gradient(to right,#0f2027,#203a43,#2c5364);
color:white;
}
</style>
""", unsafe_allow_html=True)

# Title
st.title("⚡ Renewable Energy Performance Dashboard")
st.markdown("### Futuristic Renewable Energy Monitoring & Prediction")

# Load Dataset
@st.cache_data
def load_data():
    df = pd.read_excel("renewable_energy_dataset.xlsx")
    
    df.columns = df.columns.str.strip()
    
    df["Date"] = pd.to_datetime(df["Date"])
    df["Year"] = df["Date"].dt.year
    
    return df

df = load_data()

# Sidebar Filters
st.sidebar.header("🔍 Filters")

energy = st.sidebar.multiselect(
    "Energy Type",
    df["Energy Type"].unique(),
    default=df["Energy Type"].unique()
)

year = st.sidebar.multiselect(
    "Year",
    df["Year"].unique(),
    default=df["Year"].unique()
)

state = st.sidebar.multiselect(
    "State",
    df["State"].unique(),
    default=df["State"].unique()
)

df = df[
    (df["Energy Type"].isin(energy)) &
    (df["Year"].isin(year)) &
    (df["State"].isin(state))
]

# KPI Cards
col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "⚡ Total Generation",
    f"{df['Generation (MW)'].sum():,.0f}"
)

col2.metric(
    "💰 Total Profit",
    f"{df['Profit'].sum():,.0f}"
)

col3.metric(
    "🌱 CO2 Saved",
    f"{df['CO2 Saved (tons)'].sum():,.0f}"
)

col4.metric(
    "⚙️ Avg Efficiency",
    f"{df['Efficiency (%)'].mean():.2f}"
)

st.markdown("---")

# Best Resource
st.subheader("🏆 Best Renewable Resource")

best = df.groupby("Energy Type")["Generation (MW)"].sum().idxmax()

st.success(f"Best Performing Resource: {best}")

# Bar Chart
st.subheader("⚡ Energy Generation Comparison")

fig1 = px.bar(
    df,
    x="Energy Type",
    y="Generation (MW)",
    color="Energy Type",
    template="plotly_dark"
)

st.plotly_chart(fig1, use_container_width=True)

# Pie Chart
st.subheader("📊 Resource Contribution")

fig2 = px.pie(
    df,
    names="Energy Type",
    values="Generation (MW)",
    template="plotly_dark"
)

st.plotly_chart(fig2, use_container_width=True)

# Donut Chart
st.subheader("🍩 Performance Score Distribution")

fig3 = px.pie(
    df,
    names="Energy Type",
    values="Performance Score",
    hole=0.5,
    template="plotly_dark"
)

st.plotly_chart(fig3, use_container_width=True)

# Year Wise Analysis
st.subheader("📈 Year Wise Analysis (2023-2025)")

year_data = df.groupby("Year")["Generation (MW)"].sum().reset_index()

fig4 = px.line(
    year_data,
    x="Year",
    y="Generation (MW)",
    markers=True,
    template="plotly_dark"
)

st.plotly_chart(fig4, use_container_width=True)

# Performance Score
st.subheader("📊 Plant Performance Score")

fig5 = px.bar(
    df,
    x="Plant Name",
    y="Performance Score",
    color="Energy Type",
    template="plotly_dark"
)

st.plotly_chart(fig5, use_container_width=True)

# Downtime Analysis
st.subheader("⚠️ Downtime Analysis")

fig6 = px.bar(
    df,
    x="Plant Name",
    y="Downtime (Hours)",
    color="Energy Type",
    template="plotly_dark"
)

st.plotly_chart(fig6, use_container_width=True)

# Alert Trend
st.subheader("🚨 Alert Trend")

alert_data = df.groupby("Year")["Alert Count"].sum().reset_index()

fig7 = px.line(
    alert_data,
    x="Year",
    y="Alert Count",
    markers=True,
    template="plotly_dark"
)

st.plotly_chart(fig7, use_container_width=True)

# Prediction
st.subheader("🔮 Future Energy Prediction")

df["Days"] = (df["Date"] - df["Date"].min()).dt.days

X = df[["Days"]]
y = df["Generation (MW)"]

model = LinearRegression()
model.fit(X, y)

future = np.array(
    range(df["Days"].max(),
    df["Days"].max()+365)
).reshape(-1,1)

prediction = model.predict(future)

future_dates = pd.date_range(
    start=df["Date"].max(),
    periods=365
)

forecast = pd.DataFrame({
    "Date": future_dates,
    "Prediction": prediction
})

fig8 = px.line(
    forecast,
    x="Date",
    y="Prediction",
    template="plotly_dark"
)

st.plotly_chart(fig8, use_container_width=True)

# Dataset View
st.subheader("📋 Dataset Overview")

st.dataframe(df)