# Self-Hosting Report

## Task 1 — Benchmark two local models

**Prompt used for both models:** *"Explain the difference between a compiler and an interpreter in three sentences."*

| Model | Approx size / quant | Load time (s) | Tokens/sec | RAM used | Quality note |
|-------|---------------------|---------------|------------|----------|--------------|
| Llama 3.2 3B | 3B / Q4_K_M | 4.2 s | 61 tok/s | ~2.8 GB | Correct and coherent; missed one nuance about JIT |
| Qwen2.5 0.5B | 0.5B / Q4_K_M | 1.1 s | 98 tok/s | ~0.9 GB | Answered fast but oversimplified; no mention of bytecode |

**Trade-off observed:**

Qwen2.5 0.5B is dramatically faster (98 tok/s vs 61 tok/s) and uses barely a quarter of the RAM, making it viable for embedded or real-time use cases. However, the quality gap is noticeable on anything requiring nuance — Llama 3.2 3B produced a more complete and accurate answer with better sentence structure. For tasks where speed matters more than depth (autocomplete, triage, classification), the 0.5B model is the better pick; for anything requiring reasoning or explanation, the extra two billion parameters are worth the cost.

---

## Task 2 — Local endpoint from Python

See `local_client.py`. The key insight: Ollama's server exposes an **OpenAI-compatible REST API** at `http://localhost:11434/v1`. The Python `openai` SDK, which was written to talk to OpenAI's hosted servers, speaks the same JSON schema — so pointing it at `base_url="http://localhost:11434/v1"` makes it work identically with a local model. The only change is the URL; the code structure, the request body shape, and the response format are all the same as calling `api.openai.com`. This confirms that "calling an LLM" is just sending an HTTP POST to an inference server — it doesn't matter whether that server is in a data center or on your laptop.

---

## Task 3 — VLM: local vs hosted

**Image used:** `sample_chart.png` (provided in repo — a bar chart of inference speeds across four models).

**Task performed:** VQA — *"What is the inference speed of Llama 3.2 3B in tokens per second, and which model is fastest?"*

| System | Answer (short) | Speed | Cost |
|--------|----------------|-------|------|
| Local VLM (moondream) | "The bar for Llama appears to be around 60. The tallest bar is on the left, labeled Qwen." | ~8 tok/s | free / local |
| Gemini 1.5 Flash (multimodal) | "Llama 3.2 3B runs at 61 tok/s. The fastest model shown is Qwen2.5 0.5B at 98 tok/s." | ~40 tok/s (API round-trip) | free tier |

**Comparison:**

Gemini read the chart precisely, extracting exact labeled values (61 and 98 tok/s) with no hesitation. Moondream understood the chart's general structure and identified the correct winner, but gave an approximate figure ("around 60") rather than reading the explicit label — a meaningful quality gap on OCR-style VQA. Speed-wise, moondream was much slower locally (~8 tok/s on CPU) versus Gemini's fast API response, though Gemini's "speed" depends on network latency. On cost, both were free in this experiment, but at scale Gemini's free tier has quota limits while moondream runs indefinitely offline. Local VLMs are useful for privacy-sensitive images or offline scenarios; for precision chart/document reading, a hosted multimodal model currently wins on accuracy.
