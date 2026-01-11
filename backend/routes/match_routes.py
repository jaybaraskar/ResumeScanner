from fastapi import APIRouter
from services.matching_service import match_resume_with_jd

router = APIRouter()

@router.post("/match")
def match_resume(parsed_resume: dict, parsed_jd: dict):
    result = match_resume_with_jd(parsed_resume, parsed_jd)
    return result
