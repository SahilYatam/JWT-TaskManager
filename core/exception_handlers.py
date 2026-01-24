from fastapi import Request
from fastapi.responses import JSONResponse

from services.auth_service import UserAlreadyExistsError, InvalidCredentialsError
from services.session_service import SessionExpiredError, SessionNotFoundError
from services.todo_service import TodoNotFoundError

async def user_already_exists_handler(request: Request, exc: UserAlreadyExistsError):
    return JSONResponse(
        status_code=400,
        content={"detail": str(exc)}
    )

async def invalid_credentials_handler(request:Request, exc: InvalidCredentialsError):
    return JSONResponse(
        status_code=401,
        content={"detail": str(exc)}
    )

async def session_expired_handler(request:Request, exc: SessionExpiredError):
    return JSONResponse(
        status_code=401,
        content={"detail": str(exc)}
    )

async def session_not_found_handler(request:Request, exc: SessionNotFoundError):
    return JSONResponse(
        status_code=404,
        content={"detail": str(exc)}
    )

async def todo_not_found_handler(request: Request, exc: TodoNotFoundError):
    return JSONResponse(
        status_code=404,
        content={"detail": str(exc)}
    )
