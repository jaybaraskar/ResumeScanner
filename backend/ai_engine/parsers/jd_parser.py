import json
from ai_engine.llm.llm_client import call_llm
from ai_engine.llm.prompt_templates import JD_PARSER_PROMPT

def parse_job_description(text: str) -> dict:
    prompt = JD_PARSER_PROMPT.format(text=text)
    response = call_llm(prompt)

    try:
        return json.loads(response)
    except json.JSONDecodeError:
        return {
            "required_skills": [],
            "preferred_skills": [],
            "minimum_experience": "",
            "job_role": ""
        }
