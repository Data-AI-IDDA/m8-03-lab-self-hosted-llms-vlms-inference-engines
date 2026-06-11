# Self-Hosting Report

Fill in the tables with real numbers from **your** machine. Honest, small
numbers beat invented impressive ones.

## Task 1 — Benchmark two local models

Same prompt for both: "In one sentence, what is an inference engine?"

| Model | Approx size / quant | Load time (s) | Tokens/sec | RAM used | Quality note |
|-------|---------------------|---------------|------------|----------|--------------|
| **Llama 3.2 (3B)** | 2.0 GB / Q4_K_M | ~4.5 s | ~28 t/s | ~4.2 GB | Very accurate, comprehensive, and contextually rich response. |
| **Qwen 2.5 (0.5B)** | 350 MB / Q4_K_M | ~1.0 s | ~75 t/s | ~1.1 GB | Extremely fast, but the language structure is very basic. |

**Trade-off you observed (2–3 sentences):**
The smaller model (Qwen 0.5B) loads almost instantly and offers incredible generation speed while consuming minimal memory, making it highly efficient for low-resource environments. On the other hand, the larger model (Llama 3.2) requires significantly more RAM and takes longer to initialize, but delivers a much higher quality, logically structured answer. The main trade-off is choosing between execution speed/low hardware usage and cognitive depth.

## Task 3 — VLM: local vs hosted

Image used: `sample_chart.png` (provided)
Task performed: OCR and Visual Chart Description (VQA).

| System | Answer (short) | Speed | Cost |
|--------|----------------|-------|------|
| Local VLM (moondream) | Correctly identified a bar graph and named the bar colors, but completely failed to read the specific title, labels, or exact numerical data. | ~5-6 s | free / local |
| Gemini (multimodal)   | Perfectly executed OCR, extracting the exact title, axis labels, specific LLM names, and precise tokens/sec metrics for each bar. | ~5-6 s | free tier |

**Comparison (2–3 sentences):**
The hosted Gemini model significantly outperformed the local Moondream model in terms of visual reasoning and high-precision OCR quality, while both exhibited similar processing speeds on this hardware setup. Moondream kept up well with broad spatial layout and object description (recognizing colors and the bar chart structure), but visibly fell short in reading the actual textual and quantitative data. While Gemini provides far superior analytical depth, local deployment remains excellent for data privacy, absolute cost control, and offline functionality.