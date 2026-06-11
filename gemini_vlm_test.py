import os
import time
from pathlib import Path

from dotenv import load_dotenv
from google import genai
from google.genai import types
from google.genai.errors import ClientError

load_dotenv()

IMAGE_PATH = Path("image.png")
QUESTION = "What does this chart show? Which model appears faster?"

if not IMAGE_PATH.is_file():
    raise FileNotFoundError(f"Image not found: {IMAGE_PATH}")

api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    print("Gemini skipped: GEMINI_API_KEY is missing.")
    raise SystemExit(0)

client = genai.Client(api_key=api_key)
image_bytes = IMAGE_PATH.read_bytes()

try:
    start = time.time()
    response = client.models.generate_content(
        model="gemini-2.0-flash",
        contents=[
            types.Part.from_bytes(
                data=image_bytes,
                mime_type="image/png",
            ),
            QUESTION,
        ],
    )
    elapsed = time.time() - start

    print("Model: Gemini 2.0 Flash")
    print("Question:", QUESTION)
    print("Elapsed:", round(elapsed, 2), "s")
    print("Answer:")
    print(response.text)

except ClientError as exc:
    if getattr(exc, "status_code", None) == 429:
        print("Gemini skipped: 429 RESOURCE_EXHAUSTED.")
        print("The free-tier quota for this project/model was exhausted or unavailable.")
        print("Use the local moondream result for the report and mark Gemini as N/A.")
    else:
        print(f"Gemini request failed: {exc}")
    raise SystemExit(0)