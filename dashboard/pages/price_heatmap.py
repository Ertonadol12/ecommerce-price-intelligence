import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

import streamlit as st

# MUST BE FIRST
st.set_page_config(layout="wide", page_title="Price Heatmap", menu_items={'Get Help': None, 'Report a bug': None, 'About': None})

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

st.title("🔥 Price Heatmap")
df = load_data()

if not df.empty:
    heat = df.groupby(['retailer', 'title'])['price'].mean().reset_index()
    fig = px.density_heatmap(heat, x='retailer', y='title', z='price', title='Avg Price Heatmap')
    st.plotly_chart(fig)
else:
    st.info("No data available yet.")