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

MODEL = "llama3.2:3b"  # a model pulled locally with `ollama pull llama3.2:3b`


def main() -> None:
    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": "You are a concise assistant."},
            {"role": "user", "content": "In one sentence, what is an inference engine?"},
        ],
    )
    print(response.choices[0].message.content)


# ---------------------------------------------------------------------------
# Reflection: why is this "the same shape" as a hosted Gemini call?
# ---------------------------------------------------------------------------
# Yesterday's hosted call and this local call are structurally identical:
#
#   1. Same protocol. Both are just an HTTPS/HTTP POST carrying a JSON body
#      with a `model` field and a `messages` list of {role, content} objects,
#      and both return JSON with `choices[].message.content`. I'm literally
#      using the *same* `openai` SDK class for both.
#
#   2. Only the address changes. For the cloud I'd point `base_url` at the
#      provider's domain and pass a real secret API key. Here I point
#      `base_url` at http://localhost:11434/v1 and the key ("ollama") is a
#      throwaway the server ignores. Swap those two values and the rest of
#      the code is untouched.
#
#   3. Same mental model. "Calling an LLM" is never magic — it's a request to
#      an inference server that happens to host model weights. Whether that
#      server is Google's data center or my own laptop is an implementation
#      detail behind the URL. The contract (request shape -> response shape)
#      is what stays constant, which is exactly why the OpenAI-compatible API
#      lets me move between hosted and self-hosted with a one-line change.


if __name__ == "__main__":
    main()
