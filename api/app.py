from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from api.utils.logging import logger
from .lifecycle import lifespan
from .exception_handlers import register_exception_handlers
from .routers import api_router


def create_app() -> FastAPI:
    app = FastAPI(
        title="Seek Bot Dashboard",
        description="Automated Job Application System - Powered by THE Browser Overlord",
        version="1.0.0",
        lifespan=lifespan,
    )

    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    app.mount("/static", StaticFiles(directory="web/static"), name="static")
    templates = Jinja2Templates(directory="web/templates")

    app.include_router(api_router, prefix="/api")

    @app.get("/")
    async def dashboard(request: Request):
        return templates.TemplateResponse("index.html", {"request": request})

    register_exception_handlers(app)

    logger.info("FastAPI application created")
    return app 