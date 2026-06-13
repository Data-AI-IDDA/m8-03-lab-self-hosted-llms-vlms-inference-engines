# Self-Hosting Report

> Models ran on Google Colab (T4 GPU runtime, CPU inference). RAM delta measured via psutil.

## Task 1 — Benchmark two local models

Same prompt for both: *"In 3-5 sentences, explain what an inference engine is and why it matters for deploying machine learning models."*

| Model | Approx size / quant | Load time (s) | Tokens/sec | RAM used | Quality note |
| ----- | ------------------- | ------------- | ---------- | -------- | ------------ |
| llama3.2:3b | 3B / Q4_K_M | 96.8 | 1.1 | ~0.64 GB | Detailed, coherent explanation |
| qwen2.5:0.5b | 0.5B / Q4_K_M | 71.8 | 3.5 | ~0.47 GB | Detailed, coherent explanation |

**Trade-off observed (2–3 sentences):**
> `llama3.2:3b` delivered a focused, 3-sentence answer at only 1.1 tok/s, using ~0.64 GB RAM — coherent but slow on CPU. `qwen2.5:0.5b` was 3× faster at 3.5 tok/s and used less RAM (~0.47 GB), yet it over-generated a verbose 5-point list format instead of the requested 3–5 sentences, indicating weaker instruction-following despite its speed advantage. The trade-off is clear: the larger model produces more precise, well-scoped output while the smaller model is faster and lighter but tends to over-explain and deviate from format constraints.

## Task 3 — VLM: local vs hosted

Image used: `sample_chart.png` (provided in repo). Task performed: VQA — *"How many bars are in this chart, and what does the tallest bar represent?"*

| System                | Answer (short)                                      | Speed  | Cost         |
| --------------------- | --------------------------------------------------- | ------ | ------------ |
| Local VLM (moondream) | Counted only 1 bar; misidentified chart content     | 48.6s  | free / local |
| Gemini (multimodal)   | Correctly identified 4 bars; tallest = Qwen2.5 0.5B at 98 tok/s | 2.9s | free tier |

**Comparison (2–3 sentences):**
> Gemini answered correctly and with detail — it identified all 4 bars and accurately named the tallest bar (Qwen2.5 0.5B, 98 tok/s) — while moondream hallucinated entirely, claiming there was only one bar and describing unrelated content about page loading speeds. On speed, Gemini was roughly 17× faster (2.9s vs 48.6s) despite running on a remote server, because moondream ran on CPU without GPU acceleration. Cost-wise both were free, but moondream's quality was too poor for any real VQA task, whereas Gemini's free tier delivered production-grade accuracy.
