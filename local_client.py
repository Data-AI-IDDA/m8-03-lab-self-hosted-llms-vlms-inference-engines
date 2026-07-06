from openai import OpenAI

# Point the OpenAI client at your LOCAL Ollama server instead of the cloud.
client = OpenAI(
    base_url="http://localhost:11434/v1",
    api_key="ollama",  # required by the client, but ignored by Ollama
)

# Using the small model specified in the setup instructions
MODEL = "llama3.2:3b" 

def main() -> None:
    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": "You are a concise assistant."},
            {"role": "user", "content": "In one sentence, what is an inference engine?"},
        ],
    )
    print("Model Response:")
    print(response.choices[0].message.content)

    # TODO (reflection): in a comment or a print, explain in your own words
    # why this is "the same shape" as yesterday's hosted Gemini call.
    
    """
    REFLECTION:
    This call is "the same shape" as a hosted Gemini call because an LLM is 
    fundamentally just an inference engine accessed via an HTTP request. Whether 
    the model is hosted on Google's massive server farms or running right here on my 
    laptop's CPU, the architecture of the request is identical. We send a standardized 
    JSON payload (with roles and messages) to a specific URL endpoint, and the server 
    processes the weights and returns the text. The only difference is routing the 
    request to `localhost` rather than a cloud URL.
    """

if __name__ == "__main__":
    main()