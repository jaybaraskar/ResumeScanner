import json
from ai_engine.llm.llm_client import call_llm
from ai_engine.llm.prompt_templates import RESUME_PARSER_PROMPT

def parse_resume(text: str) -> dict:
    prompt = RESUME_PARSER_PROMPT.format(text=text)
    response = call_llm(prompt)

    try:
        return json.loads(response)
    except json.JSONDecodeError:
        return {
            "skills": [],
            "experience": "",
            "education": "",
            "job_role": ""
        }
