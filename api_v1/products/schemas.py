from datetime import datetime

from pydantic import BaseModel, ConfigDict


class ProductBase(BaseModel):
    title: str
    description: str
    price: int

class ProductCreate(ProductBase):
    pass

class ProductUpdate(ProductCreate):
    pass

class Product(ProductBase):
    model_config = ConfigDict(from_attributes=True)
    id: int


class ProductOrders(BaseModel):
    id: int
    promocode: str | None = None
    created_at: datetime


class ProductBasic(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    title: str
    description: str
    price: int
    orders: list[ProductOrders]
