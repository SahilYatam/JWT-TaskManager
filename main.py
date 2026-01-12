from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from core.config import settings
from db.database import Base, engine



# NOTE: Routers (I've to add these later)
# from auth.routes import router as auth_router
# from todos.routes import router as todo_router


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
        allow_methos=["*"],
        allow_headers=["*"],
    )


app = create_app()

# -------------------------
# Routers
# -------------------------
from routes.user_routes import router as user_router
app.include_router(user_router)


# -------------------------
# Startup / Shutdown
# -------------------------

@app.on_event("startup")
async def on_startup():
    #Create tables (dev only)
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

@app.on_event("shutdown")
async def on_shutdown():
    pass

