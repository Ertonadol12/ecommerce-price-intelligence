from sqlalchemy import Column, Integer, String, Float, Date
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()

class Product(Base):
    __tablename__ = 'products'
    id = Column(Integer, primary_key=True)
    product_id = Column(String(50))
    retailer = Column(String(20))
    title = Column(String(200))
    url = Column(String(500))

class PriceHistory(Base):
    __tablename__ = 'price_history'
    id = Column(Integer, primary_key=True)
    product_id = Column(String(50))
    retailer = Column(String(20))
    price = Column(Float)
    scraped_date = Column(Date)
