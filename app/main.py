from contextlib import asynccontextmanager

from fastapi import FastAPI
from loguru import logger

from app.api.routes import health
from app.core.config import settings


@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info("Starting %s", settings.app_name)
    yield
    logger.info("Shutting down %s", settings.app_name)


app = FastAPI(
    title=settings.app_name,
    lifespan=lifespan,
)

app.include_router(health.router, tags=["health"])
