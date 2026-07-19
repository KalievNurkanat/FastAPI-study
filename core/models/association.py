from sqlalchemy import ForeignKey, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship
from .base import Base
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .products import Product
    from .orders import Order


class OrderProduct(Base):
    __tablename__ = "order_product_association"
    __table_args__ = (
        UniqueConstraint(
            "order_id",
            "product_id",
            name="idx_unique_order_product"
        ),
    )

    id: Mapped[int] = mapped_column(
        primary_key=True
    )
    order_id: Mapped[int] = mapped_column(
        ForeignKey("orders.id")
    )
    product_id: Mapped[int] = mapped_column(
        ForeignKey("products.id")
    )
    count: Mapped[int] = mapped_column(
        default=1,
        server_default="1"
    )
    # unit_price: Mapped[int] = mapped_column(default=1)
    order: Mapped["Order"] = relationship(
        back_populates="product_details", 
        overlaps="orders, products"
    )
    product: Mapped["Product"] = relationship(
        back_populates="order_details",
        overlaps="orders, products"
    )


