from fastapi import Response
from core.config import settings

IS_PROD = settings.ENVIRONMENT == "production"

def set_auth_cookies(
        response: Response,
        secret_key: str,
        refresh_token: str,
):
    response.set_cookie(
        key="secret_token",
        value=secret_key,
        httponly=True,
        secure=False,
        samesite="lax",
        max_age=settings.SECRET_KEY_EXPIRE_MINUTES * 60,
        path="/"
    )

    response.set_cookie(
        key="refresh_token",
        value=refresh_token,
        httponly=True,
        secure=False,
        samesite="lax",
        max_age=settings.REFRESH_TOKEN_EXPIRE * 60,
        path="/"
    )

def clear_auth_cookies(response: Response):
    response.delete_cookie(
        key="secret_token",
        path="/",
        secure=IS_PROD,
        samesite="lax",
    )
    response.delete_cookie(
        key="refresh_token",
        path="/",
        secure=IS_PROD,
        samesite="lax",
    )
