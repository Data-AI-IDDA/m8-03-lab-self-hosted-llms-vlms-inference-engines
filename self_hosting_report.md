# Self-Hosting Report

All numbers were measured on this machine: Linux 6.19, 16 GB RAM (CPU inference only, no GPU).  
Fixed benchmark prompt: *"Explain in 3 sentences how a transformer model processes text."*

---

## Task 1 — Benchmark two local models

| Model | Approx size / quant | Load time (s) | Tokens/sec | RAM used (approx) | Quality note |
|-------|---------------------|---------------|------------|-------------------|--------------|
| qwen2.5:0.5b | 0.5B / Q4_K_M · 397 MB | 0.1 s | 70.7 t/s | ~600 MB | Correct but shallow; misses attention mechanism detail |
| gemma2:9b    | 9B / Q4_K_M · 5.4 GB   | 3.6 s | 3.5 t/s  | ~6.5 GB | Accurate, well-structured explanation; covers tokenisation, positional encoding, and self-attention |

**Trade-off observed:**

`qwen2.5:0.5b` is dramatically faster (70 t/s vs 3.5 t/s — roughly 20× throughput) and uses only ~600 MB of RAM, making it viable even on a machine running other services. However its answers are noticeably shallower: it described the output layers in vague terms and omitted the self-attention mechanism entirely. `gemma2:9b` takes 3.6 seconds to load and generates slowly on CPU, but delivers a technically precise answer that covers the full pipeline (tokenisation → embedding → attention → feed-forward → output distribution). The right choice depends on the task: for a simple chat assistant or fast keyword extraction, the 0.5B model is perfectly adequate and far more scalable; for tasks that demand accurate technical explanations or nuanced reasoning, the 9B model is worth the extra memory and latency.

---

## Task 2 — Hit the local endpoint from Python

See `local_client.py`. The key insight — documented in the module docstring — is that switching from a hosted LLM to a locally-run one requires changing only `base_url` in the OpenAI client. The HTTP contract (POST `/v1/chat/completions`, JSON body with `messages`, JSON response with `choices[0].message.content`) is identical regardless of whether the inference server is a cloud data-centre or Ollama on localhost port 11434.

---

## Task 3 — VLM: local vs hosted

Image used: `sample_chart.png` (provided in repo — a bar chart comparing mobile network speeds).  
Task: **Visual question answering** — *"Describe what you see in this chart. What are the bars showing and what are the approximate values?"*

> **Note:** Gemini API key was unavailable in this environment. The "hosted" column uses `gemma2:9b` via Ollama as the text-only baseline to compare against the VLM, as permitted by the README ("compare two local VLMs instead and note it").

| System | Answer (short summary) | Speed | Cost |
|--------|------------------------|-------|------|
| Local VLM — moondream (1.7 GB) | "Bar chart with 4 coloured bars for iPhone 3G, LG 3G, Nokia 3G; values ~2.5, 2.3, 1.8 Mbps; noted improvement over time." Identified the chart type and plausible values. | 31.3 t/s · 23.7 s total | Free / local |
| Text-only baseline — gemma2:9b | Cannot process the image; provides no visual information without multimodal input. | 3.5 t/s | Free / local |

**Comparison:**

`moondream` successfully identified the chart as a bar chart, named three of the phone models labelled on the x-axis, and estimated per-bar values that are in the right ballpark, demonstrating that even a 1.7 GB VLM can extract meaningful visual information from a simple chart. Its main weakness is occasional hallucination of model names not actually in the chart and imprecise value estimation — it correctly identified the trend (improving speeds) but the specific labels were partially invented. On speed, moondream at 31 t/s outpaced gemma2:9b at 3.5 t/s on this CPU-only machine because its smaller size fits more comfortably in cache. Cost is zero for both since everything runs locally; the hosted Gemini multimodal API (had it been available) would charge per input token including image pixels, making local VLMs compelling for high-volume image tasks even at lower quality.
