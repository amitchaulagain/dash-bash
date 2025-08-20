from fastapi import APIRouter

from api.utils.browser import SUPREME_BROWSER_OVERLORD

router = APIRouter()


@router.get("/browser-status")
async def browser_status():
    return SUPREME_BROWSER_OVERLORD.get_supreme_status() 