import os
from dotenv import load_dotenv
from google import genai
from app.logging.logger import logger

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError("GEMINI_API_KEY not found")

client = genai.Client(api_key=API_KEY)


def extract_with_gemini(prompt: str):

    logger.info("Using Gemini LLM")

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt,
        config={
            "temperature": 0,
            "response_mime_type": "application/json"
        }
    )

    return response.text