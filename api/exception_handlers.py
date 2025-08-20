from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from api.utils.logging import logger
from api.utils.errors import SeekBotError


def register_exception_handlers(app: FastAPI) -> None:
    @app.exception_handler(SeekBotError)
    async def seekbot_exception_handler(request: Request, exc: SeekBotError):
        logger.error(f"SeekBot error: {exc}")
        return JSONResponse(status_code=400, content={"error": str(exc), "type": "SeekBotError"})

    @app.exception_handler(Exception)
    async def global_exception_handler(request: Request, exc: Exception):
        logger.error(f"Unhandled error: {exc}")
        return JSONResponse(status_code=500, content={"error": "Internal server error", "type": "InternalError"}) 