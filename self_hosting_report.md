## Task 1 — Benchmark two local models

Same prompt for both. Get RAM from your OS activity monitor / `top`.

| Model | Approx size / quant | Load time (s) | Tokens/sec | RAM used | Quality note |
|-------|---------------------|---------------|------------|----------|--------------|
| llama3.2:3b | 3B / Q4_K_M | 4.17 | 18.0 | ~12.5 GB (80%) | Clear, structured answer with good detail |
| qwen2.5:0.5b | 0.5B / Q4_K_M | 2.74 | 28.9 | ~12.5 GB (80%) | Shorter but correct answer, less detail |

**Trade-off you observed (2–3 sentences):**
The larger llama3.2:3b model produced a more detailed and structured answer but was slower (18 tokens/sec vs 28.9). The smaller qwen2.5:0.5b responded faster, but its answer was noticeably shorter and less nuanced. For simple queries the smaller model is sufficient, but for complex reasoning the larger model is worth the extra latency.

> TODO

## Task 3 — VLM: local vs hosted

> **Note:** Gemini API could not be used due to free-tier quota limits on all
> available accounts. Two questions were asked to the local VLM (moondream)
> instead, as permitted by the lab instructions.

**Image used:** `sample_chart.png` — a bar chart comparing inference speeds
(tokens/sec) of four local models: Qwen2.5 0.5B, Llama 3.2 3B, Gemma 3 4B,
Llama 3.1 8B.

| Question | Model | Answer quality | Time | Cost |
|----------|-------|---------------|------|------|
| Describe this chart | moondream (local) | Partially correct — identified bar chart and colors, but called it "cell phones" instead of LLM models | 2.85s | $0 |
| How many bars and values? | moondream (local) | Partially correct — found 4 bars but reported wrong values (90/100/110/117 instead of 98/61/44/27) | 2.81s | $0 |

**Findings (2–3 sentences):**
Moondream correctly identified the chart type and structure but struggled with
precise text and number reading (OCR). The model confused the domain context,
describing LLM benchmarks as "cell phone models." For production use cases
requiring accurate chart or document understanding, a larger hosted VLM like
Gemini would likely produce significantly better results.