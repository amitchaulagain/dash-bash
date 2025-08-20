from fastapi import APIRouter

from .bot import router as bot_router
from .config import router as config_router
from .data import router as data_router
from .uploads import router as uploads_router
from .quick_apply import router as quick_apply_router
from .system import router as system_router

api_router = APIRouter()
api_router.include_router(bot_router)
api_router.include_router(config_router)
api_router.include_router(data_router)
api_router.include_router(uploads_router)
api_router.include_router(quick_apply_router)
api_router.include_router(system_router) 