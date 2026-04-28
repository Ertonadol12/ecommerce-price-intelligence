"""
E-commerce Price Intelligence Platform
Portfolio-ready version with sample data
"""

from database.db_manager import get_session
from database.models import Product, PriceHistory
from datetime import date, timedelta
import random

def load_sample_data():
    """Load sample product data for portfolio demonstration"""
    session = get_session()
    
    # Clear existing data
    session.query(PriceHistory).delete()
    session.query(Product).delete()
    session.commit()
    
    # Real products with realistic prices
    products = [
        ('B0B9C3H9VJ', 'Apple AirPods Pro 2', 'Amazon', 199),
        ('B09G9D7K6S', 'Apple iPhone 14', 'Amazon', 599),
        ('B0C1H26R7H', 'Samsung Galaxy S24 Ultra', 'Amazon', 1199),
        ('B08N5WRWNW', 'Sony WH-1000XM4 Headphones', 'Amazon', 348),
        ('airpods_wm', 'Apple AirPods Pro 2', 'Walmart', 189),
        ('iphone_wm', 'Apple iPhone 14', 'Walmart', 579),
        ('airpods_tg', 'Apple AirPods Pro 2', 'Target', 199),
    ]
    
    # Add products
    for pid, title, retailer, price in products:
        prod = Product(product_id=pid, retailer=retailer, title=title, url='#')
        session.add(prod)
    session.commit()
    
    # Generate 30 days of price history
    for pid, title, retailer, base_price in products:
        for day in range(30):
            variation = random.randint(-15, 15)
            day_price = max(base_price + variation, base_price - 30)
            
            ph = PriceHistory(
                product_id=pid,
                retailer=retailer,
                price=day_price,
                scraped_date=date.today() - timedelta(days=29-day)
            )
            session.add(ph)
    
    session.commit()
    print(f"✅ Loaded {session.query(Product).count()} products")
    print(f"✅ Loaded {session.query(PriceHistory).count()} price records")
    session.close()

if __name__ == '__main__':
    load_sample_data()
    print("\n🎯 Ready! Run: streamlit run dashboard/app.py")