from .base import Base
from sqlalchemy.orm import mapped_column, Mapped
from sqlalchemy import String, Text
import datetime 
from .mixins import UserMixin


class Post(UserMixin, Base):
    _user_back_populated = "post"
    title: Mapped[str] = mapped_column(String(45))
    body: Mapped[str] = mapped_column(Text)
    date: Mapped[datetime.date]

    def __str__(self):
        return f"{self.title}, {self.date}"

    

