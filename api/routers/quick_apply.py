import time
from pathlib import Path

from fastapi import APIRouter, HTTPException

from api.utils.logging import logger
from api.services.quick_apply_watcher import get_quick_apply_handler

router = APIRouter()


@router.get("/quick-apply-jobs")
async def get_quick_apply_jobs():
    try:
        handler = get_quick_apply_handler()
        data = handler.get_data()
        file_path = Path("data/seek_quick_apply_jobs.json")
        metadata = {
            "file_exists": file_path.exists(),
            "last_modified": handler.last_modified,
            "data_age_seconds": time.time() - handler.last_modified if handler.last_modified > 0 else None,
        }
        return {"data": data, "metadata": metadata, "success": True}
    except Exception as e:
        logger.error(f"Quick apply jobs retrieval failed: {e}")
        raise HTTPException(status_code=500, detail=str(e)) 