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

import time
from openai import OpenAI

# Point the OpenAI client at your LOCAL Ollama server instead of the cloud.
# This is the whole insight of the lab: "calling an LLM" is just an HTTP
# request to an inference server — wherever that server happens to run.
client = OpenAI(
    base_url="http://localhost:11434/v1",
    api_key="ollama",  # required by the client, but ignored by Ollama
)

MODELS = [
    "llama3.2:3b",
    "qwen2.5:0.5b",
]
PROMPT = "Explain what a transformer neural network is in exactly two sentences."



def benchmark(model: str) -> None:
    print(f"\n{'='*55}")
    print(f"Model: {model}")
    print(f"{'='*55}")

    # Measure wall-clock time for the full response
    start = time.perf_counter()
    response = client.chat.completions.create(
        model=model,
        messages=[
            {"role": "system", "content": "You are a concise assistant."},
            {"role": "user",   "content": PROMPT},
        ],
    )
    elapsed = time.perf_counter() - start

    answer = response.choices[0].message.content
    token_count = response.usage.completion_tokens  # tokens in the reply

    print(f"Answer     : {answer}")
    print(f"Time       : {elapsed:.2f}s")
    print(f"Tokens out : {token_count}")
    print(f"Tokens/sec : {token_count / elapsed:.1f}  ← copy this into your report")


def main() -> None:
   for model in MODELS:
       benchmark(model)

    # TODO (reflection): in a comment or a print, explain in your own words
    # why this is "the same shape" as yesterday's hosted Gemini call.
    #
    # Both calls follow the exact same pattern:
    #   1. Create a client object with a base_url and an api_key.
    #   2. Call client.chat.completions.create() with a model name + messages list.
    #   3. Read the reply from response.choices[0].message.content.
    #
    # The ONLY difference is the base_url:
    #   • Hosted Gemini  → https://generativelanguage.googleapis.com/...
    #   • Local Ollama   → http://localhost:11434/v1
    #
    # Under the hood both are just HTTP POST requests carrying JSON.
    # Ollama deliberately implements the OpenAI Chat Completions spec so that
    # any existing OpenAI-compatible client works without code changes.
    # This proves that "calling an LLM" is really just sending a JSON payload
    # to an inference server — the server can live in the cloud or on your laptop.

if __name__ == "__main__":
    main()
