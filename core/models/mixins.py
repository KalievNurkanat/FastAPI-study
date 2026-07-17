from typing import TYPE_CHECKING
from sqlalchemy.orm import mapped_column, Mapped, relationship, declared_attr
from sqlalchemy import ForeignKey

if TYPE_CHECKING:
    from .users import User


class UserMixin:
    _user_id_unique: bool = False
    _user_id_nullable: bool = False
    _user_back_populated: str | None = None
 
    @declared_attr
    def user_id(cls) -> Mapped[int]:
        return mapped_column(
            ForeignKey("users.id"),
            unique = cls._user_id_unique,
            nullable = cls._user_id_nullable
        )
    
    @declared_attr
    def user(cls) -> Mapped["User"]:
        return relationship(
            "User",
            back_populates = cls._user_back_populated
        )


