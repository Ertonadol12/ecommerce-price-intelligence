from pydantic import BaseModel, validator

class ProductModel(BaseModel):
    product_id: str
    retailer: str
    title: str
    price: float
    url: str

    @validator('price')
    def price_positive(cls, v):
        if v <= 0:
            raise ValueError('Price must be positive')
        return v
