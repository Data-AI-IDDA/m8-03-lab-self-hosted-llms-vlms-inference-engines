import requests

# Ollama OpenAI-compatible endpoint
url = "http://localhost:11434/v1/chat/completions"

payload = {
    "model": "llama3.2:3b",
    "messages": [
        {
            "role": "user",
            "content": "Explain transformer models in simple terms in 4-5 sentences."
        }
    ],
    "stream": False
}

response = requests.post(url, json=payload)

print(response.json()["choices"][0]["message"]["content"])