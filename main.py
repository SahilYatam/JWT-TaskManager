from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from core.config import settings
from db.database import Base, engine


def create_app() -> FastAPI:
    app = FastAPI(
        title="Todo APP API",
        version="1.0.0",
        debug=settings.ENVIRONMENT == "development",
    )

    # -------------------------
    # CORS
    # -------------------------
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["http://localhost:5173"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    return app


app = create_app()

# -------------------------
# Exception Handlers
# -------------------------
from core.exception_handlers import (
    user_already_exists_handler,
    invalid_credentials_handler,
    session_expired_handler,
    session_not_found_handler,
    todo_not_found_handler,
)

from services.auth_service import UserAlreadyExistsError, InvalidCredentialsError
from services.session_service import SessionExpiredError, SessionNotFoundError
from services.todo_service import TodoNotFoundError

app.add_exception_handler(UserAlreadyExistsError, user_already_exists_handler)
app.add_exception_handler(InvalidCredentialsError, invalid_credentials_handler)
app.add_exception_handler(SessionExpiredError, session_expired_handler)
app.add_exception_handler(SessionNotFoundError, session_not_found_handler)
app.add_exception_handler(TodoNotFoundError, todo_not_found_handler)


# -------------------------
# Routers
# -------------------------
from routes.auth_routes import router as auth_router
from routes.todo_routes import router as todo_router

app.include_router(auth_router)
app.include_router(todo_router)


# -------------------------
# Startup / Shutdown Events
# -------------------------

@app.on_event("startup")
async def on_startup():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)


@app.on_event("shutdown")
async def on_shutdown():
    pass
