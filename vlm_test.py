import base64
import time
import requests

IMAGE_PATH = "image.png"
QUESTION = "What does this chart show? Which model appears fastest?"

with open(IMAGE_PATH, "rb") as f:
    image_b64 = base64.b64encode(f.read()).decode("utf-8")

payload = {
    "model": "moondream",
    "prompt": QUESTION,
    "images": [image_b64],
    "stream": False,
}

start = time.time()
response = requests.post(
    "http://localhost:11434/api/generate",
    json=payload,
    timeout=120,
)
elapsed = time.time() - start

response.raise_for_status()
data = response.json()

print("Question:", QUESTION)
print("Elapsed:", round(elapsed, 2), "s")
print("Answer:")
print(data.get("response", ""))