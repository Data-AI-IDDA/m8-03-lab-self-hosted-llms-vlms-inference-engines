import base64
import requests

# Encode image
def encode_image(path):
    with open(path, "rb") as f:
        return base64.b64encode(f.read()).decode()

image_b64 = encode_image("sample_chart.png")

# Moondream VLM call
url = "http://localhost:11434/api/generate"

payload = {
    "model": "moondream",
    "prompt": "Describe the image and identify the highest value category.",
    "images": [image_b64],
    "stream": False
}

response = requests.post(url, json=payload)

print(response.status_code)
print(response.json())