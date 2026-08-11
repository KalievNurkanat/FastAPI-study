from datetime import datetime

from pydantic import BaseModel, ConfigDict


class Order(BaseModel):
    id: int
    promocode: str | None = None
    created_at: datetime


class ProductRead(BaseModel):
    id: int


class OrderProductRead(BaseModel):
    count: int
    product: ProductRead


class OrderProduct(BaseModel):
    id: int
    description: str
    title: str
    price: int


class OrderRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    promocode: str | None
    created_at: datetime
    products: list[OrderProduct]


class OrderCreate(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    promocode: str | None
    product_details: list[OrderProductRead]
    created_at: datetime

