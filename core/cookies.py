from fastapi import Response
from core.config import settings

def set_auth_cookies(
        response: Response,
        access_token: str,
        refresh_token: str,
):
    response.set_cookie(
        key="access_token",
        value=access_token,
        httponly=True,
        secure=settings.ENVIRONMENT == "production",
        samesite="strict",
        max_age=settings.ACCESS_TOKEN_EXPIRE_MINUTES * 60,
        path="/"
    )

    response.set_cookie(
        key="refresh_token",
        value=refresh_token,
        httponly=True,
        secure=settings.ENVIRONMENT == "production",
        samesite="strict",
        max_age=settings.REFRESH_TOKEN_EXPIRE * 60,
        path="/"
    )

def clear_auth_cookies(response: Response):
    response.delete_cookie(
        key="access_token",
        path="/",
        secure=settings.ENVIRONMENT == "production",
        samesite="strict"
    )
    response.delete_cookie(
        key="refresh_token",
        path="/",
        secure=settings.ENVIRONMENT == "production",
        samesite="strict"
    )
