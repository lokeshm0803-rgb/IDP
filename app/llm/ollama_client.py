
import json
from app.logging.logger import logger
import ollama


def extract_with_ollama(prompt: str):

    logger.warning("Gemini failed. Switching to Ollama (llama3.2)...")
    try:
        response = ollama.generate(
            model='llama3.2',
            prompt=prompt,
            options={'temperature': 0},
            format='json' 
        )
        return response['response']
    except Exception as e:
        return json.dumps({"error": f"Ollama failed: {str(e)}"})
    