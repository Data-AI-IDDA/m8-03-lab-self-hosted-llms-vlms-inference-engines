# Self-Hosting Report

All numbers below are real measurements from my own machine via Ollama
(`/api/generate`), not estimates. Reproduce with `python benchmark.py` and
`python vlm_compare.py`.

**Hardware:** ASUS laptop — Intel Core i7-12700H, 15.6 GB RAM, NVIDIA GeForce
RTX 4060 Laptop GPU (8 GB VRAM). Ollama 0.30.8 on Windows 11. Models ran
**100% on GPU**, so the "RAM used" column below is GPU VRAM as reported by
`ollama ps`.

## Task 1 — Benchmark two local models

Same prompt for both: *"Explain what an inference engine is and why someone
would run one locally instead of calling a hosted API. Answer in about 120
words."* Load time and tokens/sec come straight from the engine's
`load_duration` / `eval_count` / `eval_duration` metrics after unloading the
model first (cold load).

| Model | Approx size / quant | Load time (s) | Tokens/sec | RAM used (VRAM) | Quality note |
|-------|---------------------|---------------|------------|-----------------|--------------|
| llama3.2:3b   | 3B / Q4_K_M  | 54.3 | 24.5  | 2.6 GB  | Accurate, well-structured ~120-word answer; covers privacy/latency/cost reasons. |
| qwen2.5:0.5b  | 0.5B / Q4_K_M | 13.6 | 209.4 | 481 MB  | Fast and coherent but looser — drifts into generic ML phrasing and overshoots length. |

**Trade-off you observed (2–3 sentences):**

> The 0.5B model is dramatically faster (≈209 tok/s vs ≈24 tok/s — roughly 8.5×)
> and loads ~4× quicker while using about a fifth of the memory, so on a
> constrained machine it's the obvious pick for throughput. But that speed costs
> precision: llama3.2:3b stayed on-topic and gave the cleaner, more correct
> explanation, while qwen2.5:0.5b padded and generalized. The practical takeaway
> is to size the model to the task — tiny models are great for cheap, high-volume,
> low-stakes calls, and you only pay for the bigger model when answer quality
> actually matters.

## Task 2 — Local endpoint from Python

`local_client.py` calls `http://localhost:11434/v1/chat/completions` through the
`openai` SDK (just `base_url` repointed at localhost). It runs and returns a
real completion from `llama3.2:3b`. The reflection on why this is "the same
shape" as a hosted Gemini call lives in the comment block at the bottom of that
file — short version: same SDK, same request/response JSON shape, only the
`base_url` and (dummy) API key change.

## Task 3 — VLM: local vs hosted

Image used: `sample_chart.png` (provided) — a bar chart titled *"Inference Speed
by Model"* with four labeled bars. **Task performed: OCR + chart VQA** ("read
the title, list every model with its number, and name the highest").

I have **no Gemini API key available**, so per the README fallback I compared
**two local VLMs** instead of hosted Gemini and note it here.

| System | Answer (short) | Speed | Cost |
|--------|----------------|-------|------|
| Local VLM — moondream | Vague & partly wrong: "bar graph of inference speed" but hallucinated it was about **smartphones in Mbps**; read **no** numbers or model names. | ~170 tok/s, short output (~7s incl. load) | free / local |
| Local VLM — qwen2.5vl:3b | Correct: title *"Inference Speed by Model"*, all four bars read (Qwen2.5 0.5B = 98, Llama 3.2 3B = 61, Gemma 3 4B = 44, Llama 3.1 8B = 27) and named the fastest. | ~84 tok/s (~62s incl. load) | free / local |
| Gemini (multimodal) | Not run — no API key available. | — | free tier |

**Comparison (2–3 sentences):**

> On **quality** the two local VLMs were not close: qwen2.5vl:3b correctly read
> the title and every data value (true OCR + chart understanding), while
> moondream produced a confident but wrong caption — it guessed "smartphones"
> and "Mbps" and extracted no numbers at all. On **speed**, moondream is the
> lighter model (~1.2 GB VRAM, higher tok/s on a shorter answer), whereas
> qwen2.5vl is larger (~2.2 GB VRAM) and slower per token but actually does the
> job. On **cost** both are free and fully local; the only real "price" is
> VRAM and latency. Lesson: for anything requiring OCR or reading exact values,
> the tiny VLM falls down hard and the few-billion-parameter VLM earns its size.
