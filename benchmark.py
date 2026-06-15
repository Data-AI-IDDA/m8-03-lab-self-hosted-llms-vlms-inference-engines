"""
Task 1 helper — benchmark two local models on the SAME prompt.

Uses Ollama's native /api/generate endpoint because it returns real timing
metrics straight from the engine:
  - load_duration      : time to load the model into memory (ns)
  - eval_count         : number of generated tokens
  - eval_duration      : time spent generating those tokens (ns)
  - prompt_eval_count  : number of prompt tokens

tokens/sec = eval_count / (eval_duration in seconds)

We unload each model first (keep_alive=0) so the load_duration we report is a
real cold-ish load, not a warm cache hit.
"""

import json
import time

import requests

BASE = "http://localhost:11434"
PROMPT = (
    "Explain what an inference engine is and why someone would run one "
    "locally instead of calling a hosted API. Answer in about 120 words."
)
MODELS = ["llama3.2:3b", "qwen2.5:0.5b"]


def unload(model: str) -> None:
    requests.post(f"{BASE}/api/generate", json={"model": model, "keep_alive": 0})
    time.sleep(2)


def bench(model: str) -> dict:
    unload(model)
    wall_start = time.time()
    r = requests.post(
        f"{BASE}/api/generate",
        json={"model": model, "prompt": PROMPT, "stream": False},
    )
    wall = time.time() - wall_start
    d = r.json()
    load_s = d.get("load_duration", 0) / 1e9
    eval_count = d.get("eval_count", 0)
    eval_s = d.get("eval_duration", 1) / 1e9
    tps = eval_count / eval_s if eval_s else 0
    return {
        "model": model,
        "load_s": round(load_s, 2),
        "eval_count": eval_count,
        "eval_s": round(eval_s, 2),
        "tokens_per_sec": round(tps, 1),
        "wall_s": round(wall, 2),
        "response": d.get("response", "").strip(),
    }


if __name__ == "__main__":
    results = []
    for m in MODELS:
        print(f"Benchmarking {m} ...")
        res = bench(m)
        results.append(res)
        print(json.dumps({k: v for k, v in res.items() if k != "response"}, indent=2))
        print("--- answer (first 200 chars) ---")
        print(res["response"][:200])
        print()
    with open("benchmark_results.json", "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2)
    print("Saved benchmark_results.json")
