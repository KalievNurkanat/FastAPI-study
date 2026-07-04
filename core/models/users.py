from .base import Base
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy import String
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .posts import Post
    from .profiles import Profile



class User(Base):
    username: Mapped[str] = mapped_column(String(35))
    age: Mapped[int]
    post: Mapped[list['Post']] = relationship(back_populates="user")
    profile: Mapped['Profile'] = relationship(back_populates="user")

    def __repr__(self):
        return f"{self.username}, {self.age}"
