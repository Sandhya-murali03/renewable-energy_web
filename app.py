import streamlit as st
from utils import apply_custom_styles, load_data

st.set_page_config(
    page_title="Renewable Energy Dashboard",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Apply global CSS
apply_custom_styles()

# Sidebar Navigation
with st.sidebar:
    st.image("https://cdn-icons-png.flaticon.com/512/3063/3063181.png", width=80) 
    st.title("Admin Navigation")
    st.markdown("---")
    
    page = st.selectbox(
        "Select Page",
        ["Home", "Dashboard", "Comparison", "Prediction", "Sustainability", "Dataset"]
    )
    st.markdown("---")
    st.markdown("© 2026 Renewable Energy BI")

# Dynamic Page Loading
if page == "Home":
    from views import home
    home.render()
elif page == "Dashboard":
    from views import dashboard
    dashboard.render()
elif page == "Comparison":
    from views import comparison
    comparison.render()
elif page == "Prediction":
    from views import prediction
    prediction.render()
elif page == "Sustainability":
    from views import sustainability
    sustainability.render()
elif page == "Dataset":
    from views import dataset_view
    dataset_view.render()
