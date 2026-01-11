import os
import shutil
from fastapi import APIRouter, UploadFile, File
from utils.file_handler import (
    extract_text_from_pdf,
    extract_text_from_docx
)
from utils.text_cleaner import clean_text

from ai_engine.parsers.resume_parser import parse_resume

router = APIRouter()

UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

@router.post("/upload-resume")
async def upload_resume(file: UploadFile = File(...)):
    file_path = f"{UPLOAD_DIR}/{file.filename}"

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    if file.filename.endswith(".pdf"):
        text = extract_text_from_pdf(file_path)
    elif file.filename.endswith(".docx"):
        text = extract_text_from_docx(file_path)
    else:
        return {"error": "Unsupported file format"}

    cleaned_text = clean_text(text)

    parsed_resume = parse_resume(cleaned_text)

    # return {
    #     "filename": file.filename,
    #     "extracted_text": cleaned_text[:1000]  # preview only
    # }

    return {
        "filename": file.filename,
        "parsed_resume": parsed_resume
    }
