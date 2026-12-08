from google import genai
from core.config import GEMINI_API_KEY, GEMINI_MODEL
from core.prompts import SYSTEM_PROMPT, RAG_PROMPT

_client = None

def client():
    global _client
    if not GEMINI_API_KEY:
        raise RuntimeError("GEMINI_API_KEY is missing in .env")
    if _client is None:
        _client = genai.Client(api_key=GEMINI_API_KEY)
    return _client

def generate(prompt, system=SYSTEM_PROMPT):
    response = client().models.generate_content(
        model=GEMINI_MODEL,
        contents=prompt,
        config={"system_instruction": system}
    )
    return (response.text or "").strip()

def answer_question(question, history=None, context=""):
    hist = "\n".join(f"{m.get('role','user')}: {m.get('text','')}" for m in (history or [])[-8:])
    prompt = RAG_PROMPT.format(question=question, history=hist or "None", context=context or "No document evidence retrieved.")
    return generate(prompt)
