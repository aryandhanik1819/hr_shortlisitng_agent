import google.generativeai as genai
import os

from dotenv import load_dotenv

load_dotenv()

genai.configure(
    api_key=os.getenv("GEMINI_API_KEY")
)

model = genai.GenerativeModel(
    "gemini-pro"
)

def generate_justification(jd, resume):

    prompt = f"""
    You are an HR AI assistant.

    Compare this resume with the job description.

    JOB DESCRIPTION:
    {jd}

    RESUME:
    {resume}

    Give:
    1. Skills Match justification
    2. Experience justification
    3. Education justification
    4. Project justification
    5. Communication justification

    Keep each answer short and professional.
    """

    response = model.generate_content(prompt)

    return response.text