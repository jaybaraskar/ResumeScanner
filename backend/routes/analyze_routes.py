import os
import shutil
from fastapi import APIRouter, UploadFile, File, Form
from services.pipeline_service import run_full_pipeline

router = APIRouter()

UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)


@router.post("/analyze")
async def analyze_resume(
    resume: UploadFile = File(...),
    job_description: str = Form(...)
):
    resume_path = f"{UPLOAD_DIR}/{resume.filename}"

    with open(resume_path, "wb") as buffer:
        shutil.copyfileobj(resume.file, buffer)

    result = run_full_pipeline(resume_path, job_description)

    return result
