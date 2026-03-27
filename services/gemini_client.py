from google import genai
from config.settings import GEMINI_API_KEY, MODEL_NAME

def generate_roast(prompt: str):
    if not GEMINI_API_KEY:
        raise ValueError("GEMINI_API_KEY is missing! Please configure it in your .env file.")
        
    client = genai.Client(api_key=GEMINI_API_KEY)
    response = client.models.generate_content(
        model=MODEL_NAME,
        contents=prompt,
        config=genai.types.GenerateContentConfig(
            temperature=0.7,
        )
    )
    return response.text
