from fastapi import APIRouter, Depends, Form, HTTPException
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from jwt.exceptions import InvalidTokenError
from pydantic import BaseModel

from auth import utils as auth_utils
from users.schemas import UserSchema

http_bearer = HTTPBearer()

router = APIRouter(prefix="/JWT", tags=["/JWT"])


class TokenInfo(BaseModel):
    access_token: str
    token_type: str


john = UserSchema(
    username="Demetrius",
    password=auth_utils.hash_password("mouse"),
    email="john@gmail.com"
)

sam = UserSchema(
    username="Sam",
    password=auth_utils.hash_password("horse"),
    email="sam@gmail.com"
)

alex = UserSchema(
    username="alex",
    password=auth_utils.hash_password("alex"),
    email="alex@gmail.com"
)

loki = UserSchema(
    username="loki",
    password=auth_utils.hash_password("loki"),
    email="loki@gmail.com"
)


users_db: dict[str, UserSchema] = {
    john.username: john,
    sam.username: sam,
    alex.username: alex
}


def validate_auth_user(
    username: str = Form(),
    password: str = Form()
):
    unauthed_exp = HTTPException(
        status_code=401,
        detail="Invalid name or password"
    )
    
    if not (user := users_db.get(username)):
        raise unauthed_exp
    
    if  not auth_utils.validate_password(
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

@router.post("/login-jwt", response_model=TokenInfo)
def auth_user_issue_jwt(
    user: UserSchema = Depends(validate_auth_user)
):
    jwt_payload = {
        "sub": user.username,
        "username": user.username,
        "email": user.email
    }
    token = auth_utils.encode_jwt(payload=jwt_payload)
    return TokenInfo(
        access_token=token,
        token_type="Bearer"
    )


def get_current_token_payload(
    credentials: HTTPAuthorizationCredentials = Depends(http_bearer),
) -> dict:
    token = credentials.credentials
    try:
        payload = auth_utils.decode_jwt(
            token=token
        )
    except InvalidTokenError as e:
        raise HTTPException(
            status_code=401,
            detail=f"Invalid token error: {e}"
        )
    return payload


def get_current_auth_user(
    payload: dict = Depends(get_current_token_payload)
) -> UserSchema:
    username: str = payload.get("sub")
    if not (user:= users_db.get(username)):
        raise HTTPException(
            status_code=401,
            detail="token not found"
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


@router.get("/users/me/")
def auth_user_check_self_into(
    payload: dict = Depends(get_current_token_payload),
    user: UserSchema = Depends(get_current_active_user)
):
    iat = payload.get("iat")
    return {
        "username": user.username,
        "email": user.email,
        "logged in": iat
    }




