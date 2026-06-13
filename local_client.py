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

    # REFLECTION: why this is "the same shape" as yesterday's hosted Gemini call.
    #
    # When we called Gemini, we sent an HTTP POST to Google's servers with a
    # JSON body containing a model name, a list of messages, and roles. The
    # server ran the model and returned a JSON response with the generated text.
    #
    # Here we do exactly the same thing — the only difference is the base_url
    # points to localhost:11434 instead of Google's cloud, and the api_key is
    # a dummy string that Ollama ignores. The openai SDK, the JSON schema
    # (model / messages / choices[0].message.content), and our Python code are
    # all identical. An LLM call is just an HTTP request to an inference server;
    # it does not matter whether that server runs on Google's infrastructure or
    # on our own machine via Ollama.

if __name__ == "__main__":
    main()
