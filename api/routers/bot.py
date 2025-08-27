from fastapi import APIRouter, HTTPException, BackgroundTasks
from pydantic import BaseModel

from api.utils.logging import logger
from api.utils.storage import JSONStorage
from api.schemas import StatusResponse
from api.state import bot_instance as shared_bot_instance
from api.core.bot import SeekBot

router = APIRouter()


class StartBotRequest(BaseModel):
    platform: str = "seek"


@router.get("/status", response_model=StatusResponse)
async def get_bot_status() -> StatusResponse:
    try:
        storage = JSONStorage()
        if shared_bot_instance:
            status = shared_bot_instance.get_status()
        else:
            status = {"running": False, "current_task": "idle", "timestamp": storage.get_timestamp(), "platform": "seek"}

        applied_data = storage.load_applied_jobs()
        return StatusResponse(
            running=status["running"],
            current_task=status["current_task"],
            timestamp=status["timestamp"],
            applications_sent=len(applied_data),
            errors=0,
            platform=status.get("platform", "seek")
        )
    except Exception as e:
        logger.error(f"Status check failed: {e}")
        raise HTTPException(status_code=500, detail=str(e))


async def run_bot_async(platform: str = "seek"):
    try:
        if shared_bot_instance:
            await shared_bot_instance.start(platform)
    except Exception as e:
        logger.error(f"Background bot execution failed: {e}")
        if shared_bot_instance:
            shared_bot_instance.running = False
            shared_bot_instance.current_task = "error"


@router.post("/start")
async def start_bot(request: StartBotRequest, background_tasks: BackgroundTasks):
    try:
        global shared_bot_instance
        if shared_bot_instance and shared_bot_instance.running:
            raise HTTPException(status_code=400, detail="Bot is already running")
        
        # Validate platform
        valid_platforms = ["seek", "linkedin", "indeed"]
        if request.platform not in valid_platforms:
            raise HTTPException(status_code=400, detail=f"Invalid platform. Must be one of: {', '.join(valid_platforms)}")
        
        shared_bot_instance = SeekBot()
        background_tasks.add_task(run_bot_async, request.platform)
        logger.info(f"Bot started successfully for platform: {request.platform}")
        return {"message": f"Bot started successfully for {request.platform}", "status": "running", "platform": request.platform}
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


@router.post("/force-stop")
async def force_stop_bot():
    """Force stop the bot and kill all related processes"""
    try:
        if shared_bot_instance:
            # Force stop regardless of running status
            shared_bot_instance.running = False
            await shared_bot_instance.stop()
            
            # Additional emergency cleanup
            import subprocess
            cleanup_commands = [
                ["pkill", "-f", "runAiBot.py"],
                ["pkill", "-f", "chrome"],
                ["pkill", "-f", "chromedriver"],
                ["pkill", "-f", "undetected-chromedriver"]
            ]
            
            for cmd in cleanup_commands:
                try:
                    subprocess.run(cmd, capture_output=True, timeout=5)
                except (subprocess.TimeoutExpired, FileNotFoundError):
                    pass
            
            logger.info("Bot force stopped successfully")
            return {"message": "Bot force stopped successfully", "status": "stopped"}
        else:
            return {"message": "No bot instance found", "status": "stopped"}
    except Exception as e:
        logger.error(f"Force stop failed: {e}")
        raise HTTPException(status_code=500, detail=str(e)) 