import streamlit as st

st.set_page_config(layout="wide", page_title="Promo Calendar", menu_items={'Get Help': None, 'Report a bug': None, 'About': None})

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
import random
from datetime import datetime, timedelta

st.title("🎁 Promo Calendar")

# Generate placeholder promo data
dates = [datetime.today() - timedelta(days=i) for i in range(90)]
discounts = [random.choice([0, 5, 10, 15, 20, 25]) for _ in range(90)]
df = pd.DataFrame({'date': dates, 'discount_percent': discounts})

fig = px.density_heatmap(df, x='date', y='discount_percent', title='Discount Activity (Last 90 Days)')
st.plotly_chart(fig, use_container_width=True)
st.caption("Real promo data will be added after implementing coupon extraction.")