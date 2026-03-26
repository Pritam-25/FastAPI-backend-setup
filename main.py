from fastapi import FastAPI
from contextlib import asynccontextmanager
from app.api.v1 import api_router
from app.core.database import init_db


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    await init_db()
    yield
    # Shutdown (optional)
    # cleanup here


app = FastAPI(lifespan=lifespan)

app.include_router(api_router, prefix="/api/v1")


@app.get("/")
async def root():
    return {"backend is running on port 8080"}
