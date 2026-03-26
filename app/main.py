from fastapi import FastAPI
from fastapi.exceptions import RequestValidationError
from contextlib import asynccontextmanager
from app.api.v1 import api_router
from app.core.database import init_db
from app.core.exception_handler import (
    app_exception_handler,
    validation_exception_handler,
)
from app.core.exceptions import AppException
from app.schema.base_response import BaseResponse
from fastapi.middleware.cors import CORSMiddleware
from app.core.config import env


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    await init_db()
    yield
    # Shutdown (optional)
    # cleanup here


app = FastAPI(lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_origins=env.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.add_exception_handler(AppException, app_exception_handler)
app.add_exception_handler(RequestValidationError, validation_exception_handler)

app.include_router(api_router, prefix="/api/v1", tags=["version 1"])


@app.get("/")
async def root():
    return BaseResponse(
        success=True,
        message={"message": "Welcome to the Flight Booking System API"},
        data={},
    )
