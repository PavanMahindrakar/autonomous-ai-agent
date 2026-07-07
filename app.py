"""
Application entry point.
"""

from contextlib import asynccontextmanager

from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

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

# Register API routes
app.include_router(router)

# Serve static files
app.mount(
    "/static",
    StaticFiles(directory="static"),
    name="static",
)

app.mount(
    "/generated_docs",
    StaticFiles(directory="generated_docs"),
    name="generated_docs",
)

# Jinja templates
templates = Jinja2Templates(
    directory="templates",
)


@app.get(
    "/",
    response_class=HTMLResponse,
    include_in_schema=False,
)
async def home(request: Request):
    """
    Render the application homepage.
    """

    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={
            "request": request,
        },
    )