from fastapi import APIRouter, HTTPException, BackgroundTasks

from api.utils.logging import logger
from api.utils.storage import JSONStorage
from api.schemas import StatusResponse
from api.state import bot_instance as shared_bot_instance
from api.core.bot import SeekBot

router = APIRouter()


@router.get("/status", response_model=StatusResponse)
async def get_bot_status() -> StatusResponse:
    try:
        storage = JSONStorage()
        if shared_bot_instance:
            status = shared_bot_instance.get_status()
        else:
            status = {"running": False, "current_task": "idle", "timestamp": storage.get_timestamp()}

        applied_data = storage.load_applied_jobs()
        return StatusResponse(
            running=status["running"],
            current_task=status["current_task"],
            timestamp=status["timestamp"],
            applications_sent=len(applied_data),
            errors=0,
        )
    except Exception as e:
        logger.error(f"Status check failed: {e}")
        raise HTTPException(status_code=500, detail=str(e))


async def run_bot_async():
    try:
        if shared_bot_instance:
            await shared_bot_instance.start()
    except Exception as e:
        logger.error(f"Background bot execution failed: {e}")
        if shared_bot_instance:
            shared_bot_instance.running = False
            shared_bot_instance.current_task = "error"


@router.post("/start")
async def start_bot(background_tasks: BackgroundTasks):
    try:
        global shared_bot_instance
        if shared_bot_instance and shared_bot_instance.running:
            raise HTTPException(status_code=400, detail="Bot is already running")
        shared_bot_instance = SeekBot()
        background_tasks.add_task(run_bot_async)
        logger.info("Bot started successfully")
        return {"message": "Bot started successfully", "status": "running"}
    except Exception as e:
        logger.error(f"Bot start failed: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/stop")
async def stop_bot():
    try:
        if not shared_bot_instance or not shared_bot_instance.running:
            raise HTTPException(status_code=400, detail="Bot is not running")
        await shared_bot_instance.stop()
        logger.info("Bot stopped successfully")
        return {"message": "Bot stopped successfully", "status": "stopped"}
    except Exception as e:
        logger.error(f"Bot stop failed: {e}")
        raise HTTPException(status_code=500, detail=str(e)) 