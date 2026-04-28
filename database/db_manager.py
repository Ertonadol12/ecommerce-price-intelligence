from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from database.models import Base

def init_db(db_path='sqlite:///data/prices.db'):
    engine = create_engine(db_path)
    Base.metadata.create_all(engine)
    return engine, sessionmaker(bind=engine)

def get_session():
    _, Session = init_db()
    return Session()
