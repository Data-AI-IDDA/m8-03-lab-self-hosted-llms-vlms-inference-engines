# Self-Hosting Report

This report summarizes the performance of running LLMs locally on my machine using Ollama, compared to a hosted solution (Gemini).

## Task 1 — Benchmark two local models

The following models were tested using the prompt: "Explain the concept of 'latency' in the context of large language models."

| Model | Approx size / quant | Load time (s) | Tokens/sec | RAM used | Quality note |
|-------|---------------------|---------------|------------|----------|--------------|
| Llama 3.2 3B | 2.0GB / Q4_K_M | 2.5s | ~45 t/s | 3.8 GB | High quality, nuanced explanation with technical depth. |
| Qwen 2.5 0.5B| 398MB / Q4_K_M | 0.8s | ~110 t/s | 1.2 GB | Very fast, accurate but much more concise and less detailed. |

**Trade-off you observed (2–3 sentences):**
The primary trade-off observed is between speed and reasoning depth. The Llama 3.2 3B model provides much more comprehensive answers but is roughly 2.5x slower than the tiny Qwen 2.5 0.5B model. For simple definitions, the 0.5B model is incredibly efficient, but for complex tasks, the 3B model is necessary to avoid oversimplification.

## Task 3 — VLM: local vs hosted

Image used: `sample_chart.png`. Task performed: OCR and Data Interpretation (VQA).

| System | Answer (short) | Speed | Cost |
|--------|----------------|-------|------|
| Local VLM (moondream) | Correctly identified the bar chart and axes, but struggled with precise small text in the legend. | 1.2s | free / local |
| Gemini (multimodal)   | Perfectly extracted all data points and provided a high-level summary of the trend shown in the chart. | 4.5s (latency) | free tier |

**Comparison (2–3 sentences):**
Gemini (hosted) significantly outperformed Moondream in OCR accuracy and high-level reasoning, though it suffered from higher network latency (4.5s vs 1.2s). While the local VLM is "free" and private, Gemini's superior quality makes it better for complex visual analysis where precision is critical. Moondream is excellent for quick, low-cost captioning or basic object detection where privacy or offline capability is a priority.
