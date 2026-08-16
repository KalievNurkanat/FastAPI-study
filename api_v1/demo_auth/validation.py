from fastapi import Depends, Form, HTTPException
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from jwt import InvalidTokenError

from api_v1.demo_auth.helpers import (
    ACCESS_TOKEN_TYPE,
    REFRESH_TOKEN_TYPE,
    TOKEN_TYPE_FIELD,
)
from api_v1.demo_auth.users import users_db
from auth import utils as auth_utils
from users.schemas import UserSchema

http_bearer = HTTPBearer()


def validate_auth_user(
        username: str = Form(), 
        password: str = Form()
    ):
    unauthed_exp = HTTPException(
        status_code=401, 
        detail="Invalid name or password"
        )
    user = users_db.get(username)
    if not user:
        raise unauthed_exp

    if not auth_utils.validate_password(
        password=password, 
        hashed_password=user.password
    ):
        raise unauthed_exp

    if not user.active:
        raise HTTPException(
            status_code=403, 
            detail="User inactive"
        )

    return user


def get_current_token_payload(
    credentials: HTTPAuthorizationCredentials = Depends(http_bearer),
) -> dict:
    token = credentials.credentials
    try:
        payload = auth_utils.decode_jwt(token=token)
    except InvalidTokenError as e:
        raise HTTPException(
            status_code=401, 
            detail=f"Invalid token error: {e}"
        )
    return payload


def validate_token_type(
        payload: dict,
        token_type: str
) -> bool:
    current_token_type = payload.get(TOKEN_TYPE_FIELD)
    if current_token_type == token_type:
        return True 
    raise HTTPException(
            status_code=401, 
            detail=f"token type {token_type} is not access"
        )


def get_current_auth_user(
    payload: dict = Depends(get_current_token_payload),
) -> UserSchema:
    validate_token_type(payload, ACCESS_TOKEN_TYPE)
    username: str = payload.get("sub")
    if not (user := users_db.get(username)):
        raise HTTPException(
            status_code=401, 
            detail="token not found"
        )

    return user


def get_current_user_for_refresh(
    payload: dict = Depends(get_current_token_payload),
) -> UserSchema:
    validate_token_type(payload, REFRESH_TOKEN_TYPE)
    username: str = payload.get("sub")
    if not (user := users_db.get(username)):
        raise HTTPException(
            status_code=401, 
            detail="token not found or is not refresh"
        )

    return user


def get_current_active_user(
        user: UserSchema = Depends(get_current_auth_user)
    ):
    if user.active:
        return user

    raise HTTPException(
        status_code=403, 
        detail="user inactive"
    )