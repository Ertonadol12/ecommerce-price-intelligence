import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

import streamlit as st

# MUST BE FIRST
st.set_page_config(layout="wide", page_title="Price Forecast", menu_items={'Get Help': None, 'Report a bug': None, 'About': None})

# Hide Streamlit branding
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

import plotly.express as px
from dashboard.data_loader import load_data

st.title("📈 Price Forecast (Prophet)")

df = load_data()
if not df.empty:
    fig = px.line(df, x='date', y='price', color='title', title='Historical Price Trend')
    st.plotly_chart(fig, use_container_width=True)
    st.info("Prophet forecast will be added in the next phase.")
else:
    st.info("No data yet. Run `python run.py` first.")