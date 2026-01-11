# import os
# from dotenv import load_dotenv
# import openai

# load_dotenv()

# openai.api_key = os.getenv("OPENAI_API_KEY")

# def call_llm(prompt: str) -> str:
#     """
#     Sends prompt to LLM and returns response text
#     """
#     response = openai.ChatCompletion.create(
#         model="gpt-3.5-turbo",
#         messages=[
#             {"role": "system", "content": "You are an expert HR resume analyst."},
#             {"role": "user", "content": prompt}
#         ],
#         temperature=0.2
#     )
#     return response["choices"][0]["message"]["content"]




def call_llm(prompt: str):
    # TEMPORARY MOCK RESPONSE (no API call)
    return """
    {
      "skills": ["java", "spring boot", "sql", "git"],
      "experience": "2 years",
      "education": "B.Tech Computer Engineering",
      "job_role": "Backend Developer"
    }
    """
