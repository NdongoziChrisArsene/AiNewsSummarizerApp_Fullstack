import os
import time
import requests
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# 🔑 Gemini API key
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

# ✅ Best Gemini endpoint (v1beta works globally)
GEMINI_MODEL = "models/gemini-2.5-flash"
GEMINI_URL = f"https://generativelanguage.googleapis.com/v1beta/{GEMINI_MODEL}:generateContent"


def _call_gemini(prompt: str, retry: int = 1) -> str | None:
    """
    Internal helper to call the Gemini API safely.
    Handles retries and returns the generated text or None.
    """
    if not GEMINI_API_KEY:
        print("[Error] ❌ Missing GEMINI_API_KEY in .env file.")
        return None

    headers = {"Content-Type": "application/json"}
    params = {"key": GEMINI_API_KEY}
    payload = {"contents": [{"parts": [{"text": prompt}]}]}

    attempt = 0
    while attempt <= retry:
        try:
            response = requests.post(
                GEMINI_URL,
                headers=headers,
                params=params,
                json=payload,
                timeout=30,
            )
            response.raise_for_status()
            data = response.json()

            # ✅ Extract text safely
            text = (
                data.get("candidates", [{}])[0]
                .get("content", {})
                .get("parts", [{}])[0]
                .get("text", "")
            )

            if text:
                return text.strip()

            print("[Warning] ⚠️ Gemini returned empty content.")
            return None

        except (requests.exceptions.Timeout, requests.exceptions.ConnectionError):
            print(f"[Retry] ⚠️ Connection issue, retrying... ({attempt + 1}/{retry + 1})")
            attempt += 1
            time.sleep(3)
            continue

        except requests.exceptions.HTTPError as e:
            status = e.response.status_code
            print(f"[Error] ❌ HTTP {status}: {e}")
            # Retry for server-side issues
            if status in [500, 502, 503, 504] and attempt < retry:
                attempt += 1
                time.sleep(3)
                continue
            return None

        except Exception as e:
            print(f"[Error] ⚠️ Unexpected error: {e}")
            return None

    print("[Error] ❌ All retry attempts failed.")
    return None


def summarize_article(text: str, target_language: str = "en") -> dict:
    """
    Summarizes the article and optionally translates the summary.
    Returns a dictionary:
    {
        "summary": "English summary or None",
        "translated_summary": "Translated summary or None"
    }
    """
    if not text or not text.strip():
        print("[Error] ❌ Empty article content.")
        return {"summary": None, "translated_summary": None}

    # 1️⃣ Generate English summary
    prompt_summary = (
        "Summarize the following article in English "
        "in 3 clear and concise sentences:\n\n" + text.strip()
    )
    english_summary = _call_gemini(prompt_summary)

    # 2️⃣ Translate if needed
    translated_summary = None
    if english_summary and target_language.lower() != "en":
        prompt_translation = (
            f"Translate the following text to {target_language.upper()} clearly and naturally:\n\n"
            f"{english_summary}"
        )
        translated_summary = _call_gemini(prompt_translation)

    print("[Result] ✅ Summarization complete.")
    return {
        "summary": english_summary,
        "translated_summary": translated_summary,
    }
