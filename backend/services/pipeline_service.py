from utils.file_handler import extract_text_from_pdf, extract_text_from_docx
from utils.text_cleaner import clean_text

from ai_engine.parsers.resume_parser import parse_resume
from ai_engine.parsers.jd_parser import parse_job_description
from services.matching_service import match_resume_with_jd


def run_full_pipeline(resume_file_path: str, jd_text: str):
    # 1️⃣ Extract resume text
    if resume_file_path.endswith(".pdf"):
        resume_text = extract_text_from_pdf(resume_file_path)
    elif resume_file_path.endswith(".docx"):
        resume_text = extract_text_from_docx(resume_file_path)
    else:
        raise ValueError("Unsupported resume format")

    resume_text = clean_text(resume_text)
    jd_text = clean_text(jd_text)

    # 2️⃣ Parse using AI
    parsed_resume = parse_resume(resume_text)
    parsed_jd = parse_job_description(jd_text)

    # 3️⃣ Match & score
    result = match_resume_with_jd(parsed_resume, parsed_jd)

    # 4️⃣ Final response
    return {
        "parsed_resume": parsed_resume,
        "parsed_job_description": parsed_jd,
        "analysis_result": result
    }
