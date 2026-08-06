import secrets
import uuid
from time import time
from typing import Annotated

from fastapi import APIRouter, Cookie, Depends, Header, HTTPException, Response
from fastapi.security import HTTPBasic, HTTPBasicCredentials

router = APIRouter(prefix="/demo-auth", tags=["Demo Auth"])

security = HTTPBasic()

# -----BASIC LOGIN------

@router.get("/basic-auth")
def demo_basic_auth_cred(
    credentials: Annotated[HTTPBasicCredentials, Depends(security)]
):
    return {
        "message": "HI",
        "user": credentials.username,
        "password": credentials.password
    }


users = {
    "admin": "1",
    "lewis": "1"
}


def get_auth_user_username(
    credentials: Annotated[HTTPBasicCredentials, Depends(security)]
):
    unauthed_exc = HTTPException(
        status_code=401,
        detail="User not found",
        headers={"WWW-Authenticate": "Basic"}
    )

    correct_password = users.get(credentials.username)
    if correct_password is None:
        raise unauthed_exc
    
    if not secrets.compare_digest(
        credentials.password.encode("utf-8"),
        correct_password.encode("utf-8"),
    ):
        raise unauthed_exc
    
    return credentials.username


@router.get("basic-auth-username")
def demo_basic_auth_username(
    auth_username: str = Depends(get_auth_user_username),
):
    return {
        "message": f"Hi, {auth_username}",
        "username": auth_username
    }

# -----TOKEN LOGIN------

static_auth_token_username = {
    "0b9aa2aaf2030a81916ee3ad0a630": "admin",
    "4d0dab5be27cb43878b20273ef9c6cdddce": "lewis"
}


def get_username_by_static_auth_token(
    static_token: str = Header(alias="x-auth-token")
) -> str:
    if token := static_auth_token_username.get(static_token):
        return token
    
    raise HTTPException(
        status_code=401,
        detail="Token is invalid"
    )
    

@router.get("basic-auth-token")
def demo_basic_auth_token(
    auth_username: str = Depends(get_username_by_static_auth_token),
):
    return {
        "message": f"Hi, {auth_username}",
        "username": auth_username
    }


# -----COOKIE LOGIN------

COOKIES: dict[str, dict[str, any]] = {}
SESSION_ID_KEY = "web-app-session-id"


def generate_session_id() -> str:
    return uuid.uuid4().hex


def get_session_data(
    session_id: str = Cookie(alias=SESSION_ID_KEY)
) -> dict:
    if session_id not in COOKIES:
        raise HTTPException(
            status_code=401,
            detail="Not authenticated"
        )
    
    return COOKIES[session_id]
    

@router.post("/login-cookie")
def demo_auth_login_set_cookie(
    response: Response,
    auth_username: str = Depends(get_auth_user_username)
):
    session_id = generate_session_id()
    COOKIES[session_id] = {
        "username": auth_username,
        "logged-in": int(time())
    }
    response.set_cookie(SESSION_ID_KEY, session_id)

    return {"response": "ok"}


@router.get("/check-cookies")
def demo_auth_check_cookies(
    user_session_data: dict = Depends(get_session_data)
):
    username = user_session_data["username"]
    return {
        "message": f"Hello {username}!",
        **user_session_data
    }


@router.get("/logout-cookie")
def demo_auth_logout_cookie(
    response: Response,
    session_id: str = Cookie(alias=SESSION_ID_KEY),
    user_session_data: dict = Depends(get_session_data)
):
    COOKIES.pop(session_id)
    response.delete_cookie(SESSION_ID_KEY)
    username = user_session_data["username"]

    return {
        "message":f"Good bye {username}!"
    }
