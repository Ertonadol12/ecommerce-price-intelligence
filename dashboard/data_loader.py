import pandas as pd
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from database.db_manager import get_session
from database.models import PriceHistory, Product

def load_data():
    session = get_session()
    prices = session.query(PriceHistory).all()
    products = session.query(Product).all()
    
    if not prices:
        return pd.DataFrame()
    
    df = pd.DataFrame([{
        'product_id': p.product_id,
        'retailer': p.retailer,
        'price': p.price,
        'date': p.scraped_date
    } for p in prices])
    
    prod_df = pd.DataFrame([{
        'product_id': p.product_id,
        'title': p.title
    } for p in products])
    
    if not df.empty and not prod_df.empty:
        df = df.merge(prod_df, on='product_id')
    return df.sort_values('date')