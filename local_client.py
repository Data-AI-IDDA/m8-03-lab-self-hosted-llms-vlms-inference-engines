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
    api_key="ollama",  # required by the client library, but ignored by Ollama
)

MODEL = "llama3.2:3b"  # change to any model you pulled with `ollama pull`


def main() -> None:
    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": "You are a concise assistant."},
            {"role": "user", "content": "In one sentence, what is an inference engine?"},
        ],
    )
    print(response.choices[0].message.content)

    # -----------------------------------------------------------------------
    # REFLECTION: Why is this "the same shape" as a hosted Gemini/OpenAI call?
    #
    # When we called Gemini (or OpenAI) yesterday, we sent an HTTP POST to a
    # remote URL with a JSON body containing a model name and a list of
    # messages. The server ran the model and returned a JSON response with the
    # generated text inside `choices[0].message.content`.
    #
    # This local call does EXACTLY the same thing — the only difference is the
    # URL: instead of `https://api.openai.com/v1`, we point to
    # `http://localhost:11434/v1`. Ollama implements the same OpenAI REST
    # schema on purpose, so every tool, SDK, and script written for the hosted
    # API works locally without code changes.
    #
    # The takeaway: an LLM is just a function that takes text in and returns
    # text out. An inference server (Ollama, vLLM, TGI, etc.) wraps that
    # function in an HTTP endpoint. Whether the server lives in a data center
    # or on your laptop is an infrastructure detail — the protocol is the same.
    # -----------------------------------------------------------------------


if __name__ == "__main__":
    main()
