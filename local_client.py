"""
local_client.py

This script calls a locally running Ollama model through its OpenAI-compatible
HTTP endpoint.

This is the same shape as a hosted LLM API call because the client sends an
HTTP request with a model name, messages, and generation settings, then receives
a response from an inference server. The main difference is where the inference
server runs: with a hosted API it runs in the provider's cloud, while here it
runs locally on my own machine at localhost.
"""

import requests


URL = "http://localhost:11434/v1/chat/completions"
MODEL = "qwen2.5:0.5b"


payload = {
    "model": MODEL,
    "messages": [
        {
            "role": "system",
            "content": "You are a concise assistant."
        },
        {
            "role": "user",
            "content": "Explain local LLM inference in two short sentences."
        }
    ],
    "temperature": 0.2,
    "max_tokens": 120,
    "stream": False
}


response = requests.post(URL, json=payload, timeout=120)
response.raise_for_status()

data = response.json()
message = data["choices"][0]["message"]["content"]

print("Model:", MODEL)
print("Response:")
print(message)
