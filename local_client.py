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

# Set to the Llama 3.2 3B model benchmarked in Task 1
MODEL = "llama3.2:3b"  


def main() -> None:
    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": "You are a concise assistant."},
            {"role": "user", "content": "In one sentence, what is an inference engine?"},
        ],
    )
    print("--- Model Response ---")
    print(response.choices[0].message.content)
    print("----------------------")

    # Reflection: Why this is "the same shape" as a hosted API call
    """
    REFLECTION:
    This local call has exactly the same shape as a hosted API call (like yesterday's Gemini call) 
    because LLM interactions fundamentally rely on a standard stateless stateless stateless HTTP POST 
    request payload structure. Whether the request goes across the internet to Google's cloud servers 
    or just cycles through localhost to my Mac's memory via Ollama, the abstract contract is identical: 
    we pass a JSON body containing configuration dials (model, temperature) and an ordered array of 
    role-designated messages ([{"role": "system"...}, {"role": "user"...}]). 
    
    The response payload mirrors this uniformity by passing back a token generation string packed inside 
    a structured choice array along with resource usage statistics. In short, from a software engineering 
    standpoint, an LLM is decoupled from its infrastructure; it behaves just like a plug-and-play RESTful microservice.
    """


if __name__ == "__main__":
    main()