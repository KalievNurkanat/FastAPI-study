from pydantic import BaseModel, ConfigDict


class ProductBase(BaseModel):
    title: str
    description: str
    price: int
    rating: int

class ProductCreate(ProductBase):
    pass

class ProductUpdate(ProductCreate):
    pass

class Product(ProductBase):
    model_config = ConfigDict(from_attributes=True)
    id: int