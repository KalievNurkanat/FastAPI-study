from .base import Base
from sqlalchemy.orm import Mapped, relationship
from sqlalchemy import CheckConstraint
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .orders import Order
    from .association import OrderProduct


class Product(Base):
    title: Mapped[str]
    description: Mapped[str]
    price: Mapped[int]
    orders: Mapped[list["Order"]] = relationship(
        secondary="order_product_association",
        back_populates="products",
        overlaps="products_details"
    )
    order_details: Mapped[list["OrderProduct"]] = relationship(
        back_populates="product",
        overlaps="orders, products"
    )
    
    __table_args__ = (
        CheckConstraint("price >= 0",
                        name="check_price"),
    )



