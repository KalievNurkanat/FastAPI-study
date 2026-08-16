from datetime import timedelta

from auth import utils as auth_utils
from core.config import settings
from users.schemas import UserSchema

TOKEN_TYPE_FIELD = "type"
ACCESS_TOKEN_TYPE = "access"
REFRESH_TOKEN_TYPE = "refresh"


def create_jwt(
        token_type: str, 
        token_data: dict,
        expire_mins: int = settings.auth_jwt.access_token_expire_mins,
        expire_timedelta: timedelta | None = None
    ) -> str:
    jwt_payload = {
        TOKEN_TYPE_FIELD: token_type
    }
    jwt_payload.update(token_data)
    token = auth_utils.encode_jwt(
        jwt_payload,
        expire_mins=expire_mins,
        expire_timedelta=expire_timedelta
    )
    return token


def create_access_token(user: UserSchema) -> str:
    jwt_payload = {
        "sub": user.username, 
        "username": user.username, 
        "email": user.email
    }
    
    return create_jwt(
        token_type=ACCESS_TOKEN_TYPE, 
        token_data=jwt_payload,
        expire_mins=settings.auth_jwt.access_token_expire_mins
    )


def create_refresh_token(user: UserSchema) -> str:
    jwt_payload = {
        "sub": user.username
    }
    return create_jwt(
        token_type=REFRESH_TOKEN_TYPE, 
        token_data=jwt_payload,
        expire_timedelta=timedelta(minutes=settings.auth_jwt.refresh_token_expire_mins)
    )