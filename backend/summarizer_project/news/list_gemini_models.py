import os
import requests
from dotenv import load_dotenv

load_dotenv()

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

if not GEMINI_API_KEY:
    print("❌ Missing GEMINI_API_KEY in .env file.")
    exit()

# Use the correct models list endpoint
URL = "https://generativelanguage.googleapis.com/v1/models"

try:
    response = requests.get(f"{URL}?key={GEMINI_API_KEY}", timeout=10)
    response.raise_for_status()
    data = response.json()
    
    print("✅ Accessible Gemini models in your region:")
    for model in data.get("models", []):
        print("-", model.get("name"))
except requests.exceptions.RequestException as e:
    print("❌ Request failed:", e)
