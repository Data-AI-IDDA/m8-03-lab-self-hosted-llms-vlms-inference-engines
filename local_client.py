"""
Task 2 — Hit the local Ollama endpoint from Python.

Ollama exposes an OpenAI-compatible HTTP API on http://localhost:11434.
That means the SAME client code used for hosted APIs works locally too —
only the base_url changes.

Run:
    python local_client.py
"""

from openai import OpenAI

# Local Ollama server (not cloud)
client = OpenAI(
    base_url="http://localhost:11434/v1",
    api_key="ollama"  # dummy key (ignored locally)
)

MODEL = "llama3.2:3b"


def main() -> None:
    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": "You are a concise assistant."},
            {"role": "user", "content": "In one sentence, what is an inference engine?"}
        ],
        temperature=0.7
    )

    print("\n=== MODEL RESPONSE ===\n")
    print(response.choices[0].message.content)

    # Reflection (important for lab)
    print("""
    
WHY THIS IS THE SAME SHAPE AS GEMINI CALL:

This is identical to a hosted LLM API call because both use:
- HTTP request (POST)
- model name
- message list (system + user)
- optional parameters like temperature
- JSON response with generated text

The only difference is WHERE it runs:
- Gemini → cloud server (Google)
- Ollama → local server (localhost)

So the abstraction is the same:
LLM = inference server + API endpoint
""")


if __name__ == "__main__":
    main()