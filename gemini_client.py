import os
import google.generativeai as genai
from dotenv import load_dotenv 
load_dotenv()


API_KEY = "AIzaSyDFBaKzkUEPvBpT5_0sm9Bnep2Rxp9Pk1o"
if not API_KEY:
    raise RuntimeError("GOOGLE_API_KEY not set.")

genai.configure(api_key=API_KEY)
DEFAULT_MODEL = "gemini-2.5-flash"

def call_gemini(prompt: str, model: str = DEFAULT_MODEL) -> str:
    try:
        response = genai.GenerativeModel(model).generate_content(prompt)
        return response.text.strip()
    except Exception as e:
        raise RuntimeError(f"Gemini SDK call failed: {e}")
