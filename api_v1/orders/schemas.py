from datetime import datetime

from pydantic import BaseModel


class Order(BaseModel):
    id: int
    count: int
    promocode: str | None = None
    created_at: datetime


class OrderRead(BaseModel):
    id: int
    count: int


class ProductRead(BaseModel):
    id: int


class OrderProductRead(BaseModel):
    count: int
    product: ProductRead


class OrderCreate(BaseModel):
    promocode: str | None
    product_details: list[OrderProductRead]
    created_at: datetime

