
from fastapi import FastAPI, Request
from contextlib import asynccontextmanager

from app.database import (
    Base,
    engine,
    test_database_connection
)

from app.logging_config import logger
from app.routers.product import router as product_router

import time


# Application startup and shutdown
@asynccontextmanager
async def lifespan(app: FastAPI):

    logger.info("Application starting...")

    # Test database connection
    test_database_connection()

    # Create database tables
    Base.metadata.create_all(bind=engine)

    logger.info("Database tables created successfully!")

    yield

    logger.info("Application shutting down...")


# Create FastAPI application
app = FastAPI(
    title="Product Management API",
    description="FastAPI with Neon PostgreSQL",
    version="1.0.0",
    lifespan=lifespan
)


# Register Product Router
app.include_router(product_router)


# HTTP Request Logging Middleware
@app.middleware("http")
async def log_requests(request: Request, call_next):

    start_time = time.time()

    response = await call_next(request)

    process_time = (time.time() - start_time) * 1000

    logger.info(
        f"Method: {request.method} | "
        f"URL: {request.url.path} | "
        f"Status: {response.status_code} | "
        f"Time: {process_time:.2f} ms"
    )

    return response


# Home API
@app.get("/")
def home():

    logger.info("Home API accessed")

    return {
        "message": "API is running"
    }
