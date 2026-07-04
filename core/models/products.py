from .base import Base
from sqlalchemy.orm import Mapped
from sqlalchemy import CheckConstraint

class Product(Base):
    title: Mapped[str]
    description: Mapped[str]
    price: Mapped[int]
    rating: Mapped[int]

    __table_args__ = (
        CheckConstraint(
            "rating >= 0 AND rating <= 10",
            name="check_rating"
        ),
    )