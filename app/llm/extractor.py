import json
import re
from app.llm.gemini_client import extract_with_gemini
from app.llm.ollama_client import extract_with_ollama


def build_prompt(document_text:str)->str:
    return f"""
    You are a document classifier and data extraction engine.

    TASK:
    1. Determine if the provided text belongs to an INVOICE, BILL, or RECEIPT.
    2. If it is an invoice, extract the required fields.
    3. If it is NOT an invoice (e.g., letter, resume, article), set "is_invoice" to false.

    STRICT RULES:
    - Return ONLY valid JSON.
    - If "is_invoice" is false, all other fields MUST be null.
    - invoice_date format: YYYY-MM-DD
    - Do not add explanations.

    Return format:
    {{
    "is_invoice": boolean,
    "invoice_number": string | null,
    "invoice_date": string | null,
    "vendor_name": string | null,
    "total_amount": string | null,
    "gst": string | null
    }}

    Document Text:
    {document_text}
    """

def clean_json(text: str) -> str:
    text = text.strip()
    text = re.sub(r"```json", "", text)
    text = re.sub(r"```", "", text)
    
    return text.strip()

def parse_json(text: str):
    try:
        cleaned_output = clean_json(text)
        return json.loads(cleaned_output)
    except json.JSONDecodeError:
        return {
            "error": "Invalid JSON returned by model",
            "raw_output": text
        }
    

def extract_information(document_text: str):
    
    prompt = build_prompt(document_text)

    try:
        result = extract_with_gemini(prompt)
    except Exception:
        result = extract_with_ollama(prompt)

    return parse_json(result)
