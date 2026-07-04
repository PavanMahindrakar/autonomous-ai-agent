"""
Application entry point.
"""

from contextlib import asynccontextmanager

from fastapi import FastAPI

from api.routes import router
from config import APP_NAME, APP_VERSION
from utils.logger import logger


@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Handle application startup and shutdown events.
    """

    logger.info("Starting Autonomous AI Agent...")

    yield

    logger.info("Shutting down Autonomous AI Agent...")


app = FastAPI(
    title=APP_NAME,
    version=APP_VERSION,
    description="Autonomous AI Agent API",
    lifespan=lifespan,
)

app.include_router(router)