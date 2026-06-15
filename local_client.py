"""
Task 2 — Hit the local Ollama endpoint from Python.

Ollama exposes an OpenAI-compatible HTTP API on http://localhost:11434.
That means the SAME client code you used for a hosted API works here —
you only change the base_url (and the API key is a dummy value locally).

Run Ollama first (it starts a server automatically when you `ollama run`
or `ollama serve`), then:

    pip install -r requirements.txt
    python local_client.py

Why this is "the same shape" as a hosted Gemini/OpenAI call:
------------------------------------------------------------
Whether you talk to Gemini in the cloud or to Ollama on localhost, you
are making an HTTP POST to a /chat/completions endpoint that expects a
JSON body with a list of messages (role + content) and returns a JSON
response with choices[0].message.content.  The inference *server* (cloud
GPU cluster vs your laptop) is an implementation detail hidden behind
that identical HTTP contract.  Swapping base_url is the only change
needed — the client code, the message format, and the response parsing
are byte-for-byte identical.  That's the whole point: LLM APIs are just
HTTP.
"""

from openai import OpenAI

# Point the OpenAI client at your LOCAL Ollama server instead of the cloud.
# The only difference from a hosted call is base_url and a dummy api_key.
client = OpenAI(
    base_url="http://localhost:11434/v1",
    api_key="ollama",   # required by the client library, ignored by Ollama
)

MODEL = "gemma2:9b"


def main() -> None:
    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": "You are a concise assistant."},
            {"role": "user",   "content": "In one sentence, what is an inference engine?"},
        ],
    )

    print("Model     :", MODEL)
    print("Response  :", response.choices[0].message.content)
    usage = response.usage
    if usage:
        print(f"Tokens    : {usage.prompt_tokens} in / {usage.completion_tokens} out")

    # This call is structurally identical to:
    #   client = openai.OpenAI(api_key=os.environ["OPENAI_API_KEY"])
    #   response = client.chat.completions.create(model="gpt-4o", messages=[...])
    # The only diff: base_url points to localhost instead of api.openai.com.
    print("\n[Same shape as a hosted call — only base_url changed]")


if __name__ == "__main__":
    main()
