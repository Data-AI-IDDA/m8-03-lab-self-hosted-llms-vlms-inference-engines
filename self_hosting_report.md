# Self-Hosting Report

Fill in the tables with real numbers from **your** machine. Honest, small
numbers beat invented impressive ones.

## Task 1 — Benchmark two local models

Same prompt for both. Get RAM from your OS activity monitor / `top`.

| Model | Approx size / quant | Load time (s) | Tokens/sec | RAM used | Quality note |
|-------|---------------------|---------------|------------|----------|--------------|
| llama3.2:3b | 3B / Q4_K_M | 10.78 | 15.46 | ~1.8 GB | Accurate and concise. |
| qwen2.5:0.5b | 0.5B / Q4_K_M | 5.78 | 56.23 | ~400 MB | Fast, but hallucinated that London is in France. |

**Trade-off you observed (2–3 sentences):**

> The smaller model (Qwen 0.5B) is significantly faster in terms of both load time and generation speed, making it ideal for low-latency tasks. However, it suffers from a major drop in reasoning quality and factual accuracy, as seen in the "London is in France" hallucination, whereas the 3B model remained reliable.

## Task 3 — VLM: local vs hosted

Image used: `sample_chart.png` (provided). Task performed: VQA (Highest bar identification).

| System | Answer (short) | Speed | Cost |
|--------|----------------|-------|------|
| Local VLM (moondream) | Moondream-2 (~60 t/s) | ~18.0s | free / local |
| Gemini (multimodal)   | Moondream-2 (~60 t/s) | ~2.5s | free tier |

**Comparison (2–3 sentences):**

> Gemini significantly outperformed Moondream in both speed and accuracy, correctly identifying the specific data values in a few seconds. While Moondream managed to identify the general topic and the highest bar, its responses were slower and less precise on specific numerical details unless prompted multiple times.
