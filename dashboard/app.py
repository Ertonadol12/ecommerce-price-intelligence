import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import date

from database.db_manager import get_session
from database.models import PriceHistory, Product

st.set_page_config(
    layout="wide",
    page_title="E-commerce Price Intelligence",
    page_icon="📊",
    menu_items={'Get Help': None, 'Report a bug': None, 'About': None}
)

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

# Main title
st.title("📊 E-commerce Price Intelligence Platform")
st.markdown("Track prices across Amazon, Walmart, and Target in real-time")
st.markdown("---")

from dashboard.data_loader import load_data

@st.cache_data(ttl=60)
def get_data():
    return load_data()

df = get_data()

# Sidebar filters
st.sidebar.header("🔍 Filters")
retailers = st.sidebar.multiselect("Select Retailers", df['retailer'].unique(), default=df['retailer'].unique())
products = st.sidebar.multiselect("Select Products", df['title'].unique(), default=df['title'].unique()[:3])

# Filter data
filtered_df = df[df['retailer'].isin(retailers) & df['title'].isin(products)]

# Manual price update
st.sidebar.markdown("---")
st.sidebar.header("✏️ Manual Price Update")
update_product = st.sidebar.selectbox("Select Product", df['title'].unique())
update_price = st.sidebar.number_input("New Price ($)", min_value=0, max_value=5000, value=100)

if st.sidebar.button("💾 Update Price"):
    session = get_session()
    product = session.query(Product).filter_by(title=update_product).first()
    if product:
        new_record = PriceHistory(
            product_id=product.product_id,
            retailer=product.retailer,
            price=update_price,
            scraped_date=date.today()
        )
        session.add(new_record)
        session.commit()
        st.sidebar.success(f"✅ Updated {update_product} to ${update_price}")
        st.cache_data.clear()
    session.close()

# Metrics
col1, col2, col3, col4 = st.columns(4)
with col1:
    st.metric("📊 Total Products", filtered_df['product_id'].nunique())
with col2:
    st.metric("🏪 Retailers", filtered_df['retailer'].nunique())
with col3:
    st.metric("💰 Avg Price", f"${filtered_df['price'].mean():.2f}")
with col4:
    st.metric("📅 Days of Data", filtered_df['date'].nunique())

st.markdown("---")

# Chart 1: Price Trends
st.subheader("📈 Price Trends Over Time")
fig1 = px.line(filtered_df, x='date', y='price', color='title', 
               title="Price History by Product",
               labels={'price': 'Price ($)', 'date': 'Date'})
st.plotly_chart(fig1, use_container_width=True)

# Chart 2: Price Heatmap
st.subheader("🔥 Price Heatmap by Retailer")
heatmap_data = filtered_df.groupby(['retailer', 'title'])['price'].mean().reset_index()
fig2 = px.density_heatmap(heatmap_data, x='retailer', y='title', z='price',
                          title="Average Price Heatmap", color_continuous_scale="Viridis")
st.plotly_chart(fig2, use_container_width=True)

# Chart 3: Price Comparison
st.subheader("📊 Price Comparison by Retailer")
fig3 = px.box(filtered_df, x='retailer', y='price', color='retailer',
              title="Price Distribution by Retailer")
st.plotly_chart(fig3, use_container_width=True)

# Data table
with st.expander("📋 View Raw Data"):
    st.dataframe(filtered_df, use_container_width=True)

# Download button
csv = filtered_df.to_csv(index=False)
st.download_button("📥 Download Data as CSV", csv, "price_data.csv", "text/csv")

st.caption("Data updated daily | Built with Python, Streamlit, Plotly")