"""
Task 2 — Hit the local Ollama endpoint from Python.

Ollama exposes an OpenAI-compatible HTTP API on http://localhost:11434.
That means the SAME client code you used for a hosted API works here —
you only change the base URL (and the API key is a dummy value locally).

Run Ollama first (it starts a server automatically when you `ollama run`
or `ollama serve`), then:

    pip install -r requirements.txt
    python local_client.py
"""

from openai import OpenAI

# Point the OpenAI client at your LOCAL Ollama server instead of the cloud.
# This is the whole insight of the lab: "calling an LLM" is just an HTTP
# request to an inference server — wherever that server happens to run.
client = OpenAI(
    base_url="http://localhost:11434/v1",
    api_key="ollama",  # required by the client, but ignored by Ollama
)

# We pulled both llama3.2:3b and qwen2.5:0.5b in Task 1.
MODEL = "llama3.2:3b"


def main() -> None:
    print(f"Sending request to local Ollama server at http://localhost:11434/v1 using model {MODEL}...")
    try:
        response = client.chat.completions.create(
            model=MODEL,
            messages=[
                {"role": "system", "content": "You are a concise assistant."},
                {"role": "user", "content": "In one sentence, what is an inference engine?"},
            ],
            temperature=0.7,
        )
        print("\n--- Model Response ---")
        print(response.choices[0].message.content)
        print("----------------------\n")
    except Exception as e:
        print(f"\n[ERROR] Could not connect to Ollama: {e}")
        print("Make sure Ollama is running (`ollama serve`) and you have pulled the model (`ollama pull llama3.2:3b`).\n")


# ================================================================================
# REFLECTION: Why this is "the same shape" as a hosted API call (e.g. Gemini/OpenAI):
# ================================================================================
# Calling a local model via Ollama is structurally identical to calling a hosted 
# cloud API (like Gemini or OpenAI) because both leverage the standard Client-Server 
# HTTP protocol. Here's why they share the "same shape":
# 
# 1. Request Protocol (HTTP POST):
#    Both client-side SDKs make an HTTP POST request to a specific URL path 
#    (e.g., `/v1/chat/completions`).
# 
# 2. Payload Content (JSON Schema):
#    The data sent to both is serialized to JSON. It describes the same parameters:
#    the target model, a list of chat message objects (with roles 'system', 'user', 
#    'assistant'), and sampling parameters like 'temperature'.
# 
# 3. Client SDK Abstraction:
#    SDKs (like `openai` or `google-genai`) are just thin wrappers that translate 
#    Python objects/dictionaries into HTTP requests. By simply swapping the 
#    `base_url` parameter to pointing to `localhost` instead of the default cloud URL, 
#    we can use the exact same SDK codebase to talk to a local model.
# 
# 4. Infrastructure & Security:
#    The only real differences are:
#    - Network routing: Local points to loopback/localhost (127.0.0.1) on port 11434, 
#      while hosted points to global cloud servers (e.g., api.openai.com).
#      - Authentication: Hosted APIs require authorization keys to authenticate billing, 
#      whereas local engines accept payloads without keys since they run in your 
#      private, secure sandbox.
# ================================================================================

if __name__ == "__main__":
    main()
