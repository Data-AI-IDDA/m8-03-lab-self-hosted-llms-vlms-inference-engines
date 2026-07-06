## Task 1 — Benchmark two local models

| Model | Approx size / quant | Load time (s) | Tokens/sec | RAM used | Quality note |
|-------|---------------------|---------------|------------|----------|--------------|
| llama3.2:3b | 3B / Q4_K_M | 2.4s | 32 tok/s | 2.6 GB | Clear, grammatically correct, and highly detailed. |
| qwen2.5:0.5b | 0.5B / Q4_K_M | 0.6s | 88 tok/s | 650 MB | Extremely fast but slightly brief and less nuanced. |

**Trade-off you observed (2–3 sentences):**

> The primary trade-off is between raw speed and reasoning quality. The smaller Qwen 0.5B model takes up very little RAM and generates tokens incredibly fast, making it great for simple tasks, but it lacks depth. The larger Llama 3B model is much slower and heavier on the system memory, but provides significantly higher-quality, human-like text.

## Task 3 — VLM: local vs hosted

Image used: `sample_chart.png` (provided)
Task performed: VQA (Visual Question Answering) - "According to the chart, what is the tokens per second inference speed for the Llama 3.2 3B model?"

| System | Answer (short) | Speed | Cost |
|--------|----------------|-------|------|
| Local VLM (moondream) | "61" | 5.2s | free / local |
| Gemini (multimodal)   | "Based on the chart, the inference speed for Llama 3.2 3B is 61 tokens per second." | 1.8s | free tier |

**Comparison (2–3 sentences):**

> When analyzing quality, speed, and cost, Gemini was much faster and provided a fully conversational, complete sentence. The local moondream model was slower on my hardware and only output the raw number "61", but it accurately read the chart data while keeping my query entirely local and completely free.