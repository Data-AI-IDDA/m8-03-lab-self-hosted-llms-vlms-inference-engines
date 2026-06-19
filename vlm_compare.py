"""
Task 3 — VLM comparison: local moondream (Ollama) vs Gemini 1.5 Flash (hosted).

Usage:
    set GEMINI_API_KEY=your_key_here   # Windows CMD
    python vlm_compare.py
"""

import base64
import os
import time
from pathlib import Path

from openai import OpenAI
import google.generativeai as genai

# ── Config ───────────────────────────────────────────────────────────────────
IMAGE_PATH = Path("sample_chart.png")   # the provided chart image
QUESTION   = (
    "How many bars are in this chart? "
    "List each bar's label and its value."
)
# ─────────────────────────────────────────────────────────────────────────────


# ── Helper: load image as base64 ─────────────────────────────────────────────
def image_b64(path: Path) -> str:
    return base64.b64encode(path.read_bytes()).decode()


# ── Task 3a: Local VLM via Ollama (moondream) ────────────────────────────────
def ask_moondream(image_path: Path, question: str) -> tuple[str, float]:
    client = OpenAI(
        base_url="http://localhost:11434/v1",
        api_key="ollama",
    )

    b64 = image_b64(image_path)

    start = time.perf_counter()
    response = client.chat.completions.create(
        model="moondream",
        messages=[
            {
                "role": "user",
                "content": [
                    {
                        "type": "image_url",
                        "image_url": {
                            "url": f"data:image/png;base64,{b64}"
                        },
                    },
                    {"type": "text", "text": question},
                ],
            }
        ],
    )
    elapsed = time.perf_counter() - start
    answer = response.choices[0].message.content
    return answer, elapsed


# ── Task 3b: Hosted VLM via Gemini 1.5 Flash ─────────────────────────────────
def ask_gemini(image_path: Path, question: str) -> tuple[str, float]:
    api_key = os.environ.get("GEMINI_API_KEY", "")
    if not api_key:
        return "[SKIPPED] Set GEMINI_API_KEY env var to enable Gemini.", 0.0

    genai.configure(api_key=api_key)
    model = genai.GenerativeModel("gemini-1.5-flash")

    import PIL.Image
    img = PIL.Image.open(image_path)

    start = time.perf_counter()
    response = model.generate_content([question, img])
    elapsed = time.perf_counter() - start

    return response.text, elapsed


# ── Main ──────────────────────────────────────────────────────────────────────
def main() -> None:
    print(f"Image   : {IMAGE_PATH}")
    print(f"Question: {QUESTION}\n")

    print("── Local VLM: moondream (Ollama) ──────────────────────────")
    moon_answer, moon_time = ask_moondream(IMAGE_PATH, QUESTION)
    print(f"Answer : {moon_answer}")
    print(f"Time   : {moon_time:.2f}s  ← copy into report\n")

    print("── Hosted VLM: Gemini 1.5 Flash ───────────────────────────")
    gem_answer, gem_time = ask_gemini(IMAGE_PATH, QUESTION)
    print(f"Answer : {gem_answer}")
    print(f"Time   : {gem_time:.2f}s  ← copy into report")


if __name__ == "__main__":
    main()