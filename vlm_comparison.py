import time
import base64
from openai import OpenAI

# Image file and our question
image_path = "sample_chart.png"
question = "Which model has the highest inference speed and what is its exact value?"

print(f"Question: {question}\n")

# Read the image and convert it to Base64 format for Ollama
with open(image_path, "rb") as img_file:
    base64_image = base64.b64encode(img_file.read()).decode('utf-8')

# Connect to the local Ollama server
client = OpenAI(base_url="http://localhost:11434/v1", api_key="ollama")

# ==========================================
# 1. LOCAL VLM: Moondream
# ==========================================
print("--- [Local VLM 1] Moondream starting... ---")
start = time.time()
moondream_res = client.chat.completions.create(
    model="moondream",
    messages=[{
        "role": "user",
        "content": [
            {"type": "text", "text": question},
            {"type": "image_url", "image_url": {"url": f"data:image/png;base64,{base64_image}"}}
        ]
    }]
)
moondream_time = time.time() - start
print(f"Moondream Response: {moondream_res.choices[0].message.content.strip()}")
print(f"Speed: {moondream_time:.2f} seconds\n")

# ==========================================
# 2. LOCAL VLM: LLaVA
# ==========================================
print("--- [Local VLM 2] LLaVA starting... ---")
start = time.time()
llava_res = client.chat.completions.create(
    model="llava",
    messages=[{
        "role": "user",
        "content": [
            {"type": "text", "text": question},
            {"type": "image_url", "image_url": {"url": f"data:image/png;base64,{base64_image}"}}
        ]
    }]
)
llava_time = time.time() - start
print(f"LLaVA Response: {llava_res.choices[0].message.content.strip()}")
print(f"Speed: {llava_time:.2f} seconds\n")