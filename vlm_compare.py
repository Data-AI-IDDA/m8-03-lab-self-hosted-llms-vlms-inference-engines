"""
Task 3 — VLM comparison on the SAME image with the SAME question.

Hosted Gemini needs GEMINI_API_KEY (free tier). When no key is present we
fall back to comparing two LOCAL VLMs, exactly as the README allows:
"If you can't use Gemini, compare two local VLMs instead and note it."

Both local models are called through Ollama's native /api/generate with the
image base64-encoded in the `images` field. We time the wall-clock latency
and pull eval tokens/sec from the engine metrics.
"""

import base64
import os
import time

import requests

BASE = "http://localhost:11434"
IMAGE = "sample_chart.png"
QUESTION = (
    "Read this bar chart. What is its title, and which model has the highest "
    "value? List every model name with its number."
)
LOCAL_VLMS = ["moondream:latest", "qwen2.5vl:3b"]


def b64(path: str) -> str:
    with open(path, "rb") as f:
        return base64.b64encode(f.read()).decode()


def ask_local(model: str, img_b64: str) -> dict:
    start = time.time()
    r = requests.post(
        f"{BASE}/api/generate",
        json={"model": model, "prompt": QUESTION, "images": [img_b64], "stream": False},
    )
    wall = time.time() - start
    d = r.json()
    eval_count = d.get("eval_count", 0)
    eval_s = d.get("eval_duration", 1) / 1e9
    return {
        "system": model,
        "wall_s": round(wall, 2),
        "tokens_per_sec": round(eval_count / eval_s, 1) if eval_s else 0,
        "answer": d.get("response", "").strip(),
    }


def ask_gemini(path: str) -> dict:
    from google import genai

    client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])
    img = client.files.upload(file=path)
    start = time.time()
    resp = client.models.generate_content(
        model="gemini-2.0-flash", contents=[QUESTION, img]
    )
    wall = time.time() - start
    return {"system": "gemini-2.0-flash (hosted)", "wall_s": round(wall, 2),
            "tokens_per_sec": "n/a", "answer": resp.text.strip()}


if __name__ == "__main__":
    img_b64 = b64(IMAGE)
    results = []
    for m in LOCAL_VLMS:
        print(f"Asking {m} ...")
        results.append(ask_local(m, img_b64))

    if os.environ.get("GEMINI_API_KEY"):
        print("Asking hosted Gemini ...")
        results.append(ask_gemini(IMAGE))
    else:
        print("No GEMINI_API_KEY set -> comparing two LOCAL VLMs instead (README fallback).")

    print("\n================ RESULTS ================")
    for r in results:
        print(f"\n### {r['system']}  ({r['wall_s']}s, {r['tokens_per_sec']} tok/s)")
        print(r["answer"])
