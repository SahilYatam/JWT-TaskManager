from fastapi import APIRouter, Depends, Response, HTTPException
from fastapi import Cookie
from sqlalchemy.ext.asyncio import AsyncSession

from db.database import get_db
from schemas.auth_schema import UserLogin, CreateUser, AuthResponse
from services.auth_service import create_user, login_user

from services.session_service import create_session, refresh_session, delete_session
from core.cookies import set_auth_cookies, clear_auth_cookies
from core.dependencies import get_current_user
from models.user_model import User

router = APIRouter(prefix="/api/v1/auth", tags=["Auth"])


@router.get("/me", response_model=AuthResponse)
async def get_me(current_user: User = Depends(get_current_user)):
    return {
        "message": "User fetched successfully",
        "user": current_user
    }


@router.post("/signup", response_model=AuthResponse)
async def signup(
        data: CreateUser,
        response: Response,
        db: AsyncSession = Depends(get_db)
):
    user = await create_user(db, data)

    access_token, refresh_token = await create_session(db, user.id)

    set_auth_cookies(response, access_token, refresh_token)

    return {
        "message": "Signup successful",
        "user": user
    }


@router.post("/login", response_model=AuthResponse)
async def login(
        data: UserLogin,
        response: Response,
        db: AsyncSession = Depends(get_db)
):
    user = await login_user(db, data)

    secret_token, refresh_token = await create_session(db, user.id)

    set_auth_cookies(response, secret_token, refresh_token)

    return {
        "message": "Login successful",
        "user": user
    }


@router.post("/refresh-Token")
async def refresh(
    response: Response,
    refresh_token: str | None = Cookie(default=None),
    db: AsyncSession = Depends(get_db)
):
    if not refresh_token:
        raise HTTPException(status_code=401, detail="Missing refresh token")

    access_token, new_refresh_token = await refresh_session(db, refresh_token)

    set_auth_cookies(response, access_token, new_refresh_token)

    return {"message": "Token refreshed"}


@router.post("/logout")
async def logout(
        response: Response,
        refresh_token: str | None = Cookie(default=None),
        db: AsyncSession = Depends(get_db)
):
    if refresh_token:
        await delete_session(db, refresh_token)

    clear_auth_cookies(response)

    return {"message": "Logged out successfully"}