import os
from openai import OpenAI

# Task 2: Hit the local endpoint from Python
#
# WHY THIS IS THE "SAME SHAPE" AS A HOSTED API CALL:
# Under the hood, an LLM is just software running on a server that receives
# text and returns text. Whether that server is hosted in a massive Google data center
# or running locally on your laptop via Ollama, the interface (an HTTP request)
# is identical. By pointing the base_url to our localhost port (11434), we use the
# exact same Python SDK and data structures we would use for a cloud provider.

# Point the OpenAI client at your LOCAL Ollama server
client = OpenAI(
    base_url="http://localhost:11434/v1",
    api_key="ollama",  # Required by the SDK, but Ollama ignores it locally
)

MODEL = "llama3.2:3b"

def main() -> None:
    print(f"Sending request to local model: {MODEL}...")
    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": "You are a concise assistant."},
            {"role": "user", "content": "In one sentence, what is an inference engine?"},
        ],
    )
    
    print("\nResponse:")
    print(response.choices[0].message.content)

if __name__ == "__main__":
    main()