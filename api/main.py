# api/main.py
"""
FastAPI Server for Seek Bot Dashboard
Entrypoint that creates the app and runs the server
"""

import uvicorn

from api.utils.logging import setup_logging, logger
from .app import create_app


# Create app instance at module level for ASGI servers
app = create_app()


def main():
    setup_logging()
    host = "127.0.0.1"
    port = 3877
    config = {"host": host, "port": port, "reload": True, "log_level": "info"}
    logger.info(f"Starting server at http://{host}:{port}")
    uvicorn.run("api.main:app", **config)


if __name__ == "__main__":
    main()