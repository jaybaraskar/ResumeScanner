from fastapi import APIRouter
from utils.text_cleaner import clean_text
from ai_engine.parsers.jd_parser import parse_job_description

router = APIRouter()

@router.post("/job-description")
async def submit_job_description(jd_text: str):
    cleaned_jd = clean_text(jd_text)
    parsed_jd = parse_job_description(cleaned_jd)

    return {
        "parsed_job_description": parsed_jd
    }