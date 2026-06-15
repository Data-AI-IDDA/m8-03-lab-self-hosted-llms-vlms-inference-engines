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
    api_key="ollama",  # required by the client library, but ignored by Ollama locally
)

MODEL = "llama3.2:3b"


def main() -> None:
    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": "You are a concise assistant."},
            {"role": "user", "content": "In one sentence, what is an inference engine?"},
        ],
    )
    print(response.choices[0].message.content)

    # --- WHY THIS IS "THE SAME SHAPE" AS A HOSTED GEMINI CALL ---
    #
    # When we called Gemini yesterday, our code:
    #   1. Created a client pointed at Google's servers (a remote URL)
    #   2. Sent a JSON payload with a model name + list of messages
    #   3. Got back a response object and read .choices[0].message.content
    #
    # Here, we do EXACTLY the same three steps — the only difference is
    # base_url="http://localhost:11434/v1" instead of Google's endpoint.
    # The request shape (model, messages, role/content dicts) and the
    # response shape (.choices[0].message.content) are identical because
    # Ollama deliberately implements the OpenAI HTTP spec.
    #
    # This means "calling an LLM" is just an HTTP POST to an inference
    # server. That server can live in Google's data center, on AWS, or
    # on your own laptop — your Python code does not care.


if __name__ == "__main__":
    main()