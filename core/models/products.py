from typing import TYPE_CHECKING

from sqlalchemy import CheckConstraint
from sqlalchemy.orm import Mapped, relationship

from .base import Base

if TYPE_CHECKING:
    from .association import OrderProduct
    from .orders import Order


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



