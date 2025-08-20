import uuid
from pathlib import Path

from fastapi import APIRouter, HTTPException, UploadFile, File

from api.utils.logging import logger

router = APIRouter()


@router.post("/upload-resume")
async def upload_resume(resume: UploadFile = File(...)):
    try:
        allowed_types = [
            "application/pdf",
            "application/msword",
            "application/vnd.openxmlformats-officedocument.wordprocessingml.document",
        ]
        if resume.content_type not in allowed_types:
            raise HTTPException(status_code=400, detail="Only PDF, DOC, and DOCX files are allowed")

        if getattr(resume, "size", None) and resume.size > 5 * 1024 * 1024:
            raise HTTPException(status_code=400, detail="File size must be less than 5MB")

        data_dir = Path("data")
        data_dir.mkdir(exist_ok=True)

        file_extension = Path(resume.filename).suffix
        unique_filename = f"resume_{uuid.uuid4().hex[:8]}{file_extension}"
        file_path = data_dir / unique_filename

        with open(file_path, "wb") as buffer:
            content = await resume.read()
            buffer.write(content)

        logger.info(f"Resume uploaded successfully: {unique_filename}")
        return {"success": True, "filename": unique_filename, "filepath": str(file_path), "message": "Resume uploaded successfully"}
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Resume upload failed: {e}")
        raise HTTPException(status_code=500, detail=str(e)) 