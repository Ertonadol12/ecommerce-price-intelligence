import streamlit as st

st.set_page_config(layout="wide", page_title="Stock Out", menu_items={'Get Help': None, 'Report a bug': None, 'About': None})

hide_streamlit_style = """
    <style>
        .stAppDeployButton { display: none !important; }
        #MainMenu { visibility: hidden; }
        footer { visibility: hidden; }
        header { visibility: hidden; }
        .st-emotion-cache-1dj5sot { display: none !important; }
        button[data-testid="baseButton-header"] { display: none !important; }
        .st-emotion-cache-1r6slb0 { display: none !important; }
        .main > div { padding-top: 1rem; }
    </style>
"""
st.markdown(hide_streamlit_style, unsafe_allow_html=True)

import pandas as pd
import plotly.express as px

st.title("📦 Stock‑Out Duration")

st.info("Stock status tracking will be added in the next phase. This is a placeholder.")

# Placeholder data
data = pd.DataFrame({
    'Retailer': ['Amazon', 'Walmart', 'Target'],
    'Avg Days Out of Stock': [3.2, 1.5, 4.0]
})
fig = px.bar(data, x='Retailer', y='Avg Days Out of Stock', title='Average Stock‑Out Duration')
st.plotly_chart(fig, use_container_width=True)