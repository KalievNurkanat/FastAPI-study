from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column

from .base import Base
from .mixins import UserMixin


class Profile(UserMixin, Base):
    _user_id_unique = True
    _user_back_populated = "profile"
    first_name: Mapped[str | None] = mapped_column(String(45))
    last_name: Mapped[str | None] = mapped_column(String(45))

    def __str__(self):
        return f"Profile: {self.first_name}"
    