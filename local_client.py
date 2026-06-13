"""
local_client.py
===============
Sends a chat request to Ollama's OpenAI-compatible endpoint and prints the response.

WHY THIS IS "THE SAME SHAPE" AS A HOSTED GEMINI CALL
------------------------------------------------------
Yesterday we called Google's Gemini API like this (conceptually):

    POST https://generativelanguage.googleapis.com/v1/models/gemini-pro:generateContent
    Authorization: Bearer <GOOGLE_API_KEY>
    { "contents": [{ "role": "user", "parts": [{ "text": "Hello!" }] }] }

Today we call Ollama like this:

    POST http://localhost:11434/v1/chat/completions
    { "model": "llama3.2:3b", "messages": [{ "role": "user", "content": "Hello!" }] }

Both calls are just HTTP POST requests to an inference server.
The server receives your prompt, runs it through a transformer model, and streams
tokens back as JSON. The ONLY differences are:
  1. The HOST (api.google.com vs localhost:11434)
  2. The AUTH (API key vs none — Ollama trusts localhost by default)
  3. The REQUEST SCHEMA (Gemini's own format vs OpenAI-compatible format)

Because Ollama implements the OpenAI /v1/chat/completions schema, any code written
for OpenAI's API works against Ollama by just changing `base_url`. The abstraction
layer (HTTP + JSON) is identical. The model weights simply run somewhere different —
in a Google data center vs on your own laptop. This is the core insight of the lab:
an LLM is just a stateless inference server, and the client doesn't care where it runs.
"""

import time
import json
import sys

# ---------------------------------------------------------------------------
# Option A: use the `openai` SDK pointed at localhost (recommended)
# ---------------------------------------------------------------------------
try:
    from openai import OpenAI

    client = OpenAI(
        base_url="http://localhost:11434/v1",
        api_key="ollama",          # Ollama ignores this value but the SDK requires a non-empty string
    )

    MODEL = "llama3.2:3b"          # swap to "qwen2.5:0.5b" if resources are tight
    PROMPT = (
        "Explain the difference between a compiler and an interpreter "
        "in exactly three sentences."
    )

    print(f"=== local_client.py  |  model: {MODEL} ===\n")
    print(f"Prompt: {PROMPT}\n")
    print("Response:")
    print("-" * 60)

    t0 = time.perf_counter()

    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {
                "role": "system",
                "content": "You are a concise technical assistant. Follow length instructions exactly.",
            },
            {"role": "user", "content": PROMPT},
        ],
        temperature=0.2,           # low temperature → deterministic, good for benchmarking
        max_tokens=256,
    )

    elapsed = time.perf_counter() - t0

    answer = response.choices[0].message.content
    usage  = response.usage                     # prompt_tokens, completion_tokens, total_tokens

    print(answer)
    print("-" * 60)
    print(f"\n[Stats]")
    print(f"  Elapsed wall-clock time : {elapsed:.2f}s")
    print(f"  Prompt tokens           : {usage.prompt_tokens}")
    print(f"  Completion tokens       : {usage.completion_tokens}")
    print(f"  Total tokens            : {usage.total_tokens}")
    if elapsed > 0:
        print(f"  Tokens/sec (approx)     : {usage.completion_tokens / elapsed:.1f}")

# ---------------------------------------------------------------------------
# Option B: plain `requests` (no extra SDK needed)
# ---------------------------------------------------------------------------
except ImportError:
    import requests

    MODEL = "llama3.2:3b"
    PROMPT = (
        "Explain the difference between a compiler and an interpreter "
        "in exactly three sentences."
    )

    print(f"=== local_client.py (requests fallback)  |  model: {MODEL} ===\n")
    print(f"Prompt: {PROMPT}\n")
    print("Response:")
    print("-" * 60)

    t0 = time.perf_counter()

    resp = requests.post(
        "http://localhost:11434/v1/chat/completions",
        headers={"Content-Type": "application/json"},
        json={
            "model": MODEL,
            "messages": [
                {
                    "role": "system",
                    "content": "You are a concise technical assistant. Follow length instructions exactly.",
                },
                {"role": "user", "content": PROMPT},
            ],
            "temperature": 0.2,
            "max_tokens": 256,
        },
        timeout=120,
    )
    resp.raise_for_status()
    elapsed = time.perf_counter() - t0

    data   = resp.json()
    answer = data["choices"][0]["message"]["content"]
    usage  = data.get("usage", {})

    print(answer)
    print("-" * 60)
    print(f"\n[Stats]")
    print(f"  Elapsed wall-clock time : {elapsed:.2f}s")
    print(f"  Prompt tokens           : {usage.get('prompt_tokens', 'n/a')}")
    print(f"  Completion tokens       : {usage.get('completion_tokens', 'n/a')}")
    print(f"  Total tokens            : {usage.get('total_tokens', 'n/a')}")
    completion_tokens = usage.get("completion_tokens", 0)
    if elapsed > 0 and completion_tokens:
        print(f"  Tokens/sec (approx)     : {completion_tokens / elapsed:.1f}")
