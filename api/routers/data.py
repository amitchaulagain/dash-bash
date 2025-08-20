from fastapi import APIRouter, HTTPException

from api.utils.logging import logger
from api.utils.storage import JSONStorage

router = APIRouter()


@router.get("/jobs")
async def get_jobs():
    try:
        storage = JSONStorage()
        jobs = storage.load_jobs()
        return {"jobs": jobs, "count": len(jobs)}
    except Exception as e:
        logger.error(f"Jobs retrieval failed: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/applied")
async def get_applied_jobs():
    try:
        storage = JSONStorage()
        applied = storage.load_applied_jobs()
        return {"applied": applied, "count": len(applied)}
    except Exception as e:
        logger.error(f"Applied jobs retrieval failed: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/logs")
async def get_logs(limit: int = 100):
    try:
        storage = JSONStorage()
        logs = storage.load_logs()
        return {"logs": logs[-limit:], "count": len(logs)}
    except Exception as e:
        logger.error(f"Logs retrieval failed: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.delete("/data")
async def clear_data(data_type: str):
    try:
        storage = JSONStorage()
        if data_type == "jobs":
            storage.clear_jobs()
        elif data_type == "applied":
            storage.clear_applied_jobs()
        elif data_type == "logs":
            storage.clear_logs()
        elif data_type == "all":
            storage.clear_all_data()
        else:
            raise HTTPException(status_code=400, detail="Invalid data type")
        logger.info(f"Cleared {data_type} data")
        return {"message": f"Cleared {data_type} data successfully"}
    except Exception as e:
        logger.error(f"Data clearing failed: {e}")
        raise HTTPException(status_code=500, detail=str(e))


@router.post("/apply")
async def apply_to_job(job_data: dict):
    try:
        storage = JSONStorage()
        job_id = job_data.get("job_id")
        if not job_id:
            raise HTTPException(status_code=400, detail="Job ID required")
        if storage.is_job_applied(job_id):
            return {"success": False, "message": "Already applied to this job"}
        jobs = storage.load_jobs()
        job = next((j for j in jobs if j.get("id") == job_id), None)
        if not job:
            raise HTTPException(status_code=404, detail="Job not found")
        success = storage.save_applied_job(job)
        if success:
            logger.info(f"Applied to job: {job.get('title')}")
            return {"success": True, "message": "Application submitted successfully"}
        else:
            return {"success": False, "message": "Failed to save application"}
    except Exception as e:
        logger.error(f"Job application failed: {e}")
        raise HTTPException(status_code=500, detail=str(e)) 