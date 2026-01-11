RESUME_PARSER_PROMPT = """
Extract the following details from the resume text below.
Return the output strictly in JSON format.

Fields:
- skills (list of technical and soft skills)
- experience (total years or description)
- education
- job_role (most relevant role)

Resume Text:
{text}
"""

JD_PARSER_PROMPT = """
Analyze the job description below and extract requirements.
Return the output strictly in JSON format.

Fields:
- required_skills
- preferred_skills
- minimum_experience
- job_role

Job Description:
{text}
"""
