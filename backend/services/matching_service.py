from ai_engine.matching.skill_matcher import match_skills
from ai_engine.scoring.score_generator import calculate_score

def match_resume_with_jd(parsed_resume, parsed_jd):
    # resume_skills = parsed_resume.get("skills", [])
    # jd_skills = parsed_jd.get("required_skills", [])

    resume_skills = parsed_resume.get("skills", [])

    jd_skills = (
        parsed_jd.get("required_skills")
        or parsed_jd.get("skills")
        or []
    )


    matched, missing = match_skills(resume_skills, jd_skills)
    score = calculate_score(matched, len(jd_skills))

    return {
        "match_score": score,
        "matched_skills": matched,
        "missing_skills": missing
    }
