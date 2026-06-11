# Self-Hosting Report

Fill in the tables with real numbers from **your** machine. Honest, small
numbers beat invented impressive ones.

## Task 1 — Benchmark two local models

# Self-Hosting Report

**Prompt used:** "What is apple?"

| Model | Approx size / quant | Load time (s) | Tokens/sec | RAM used | Quality note |
|-------|---------------------|---------------|------------|----------|--------------|
| Llama 3.2:3b | 3B / Q4_K_M | 1.68s | 40.27 tok/s | ~2.5 GB | Highly accurate, structured, and contextualized all possible meanings (fruit, company, symbol). |
| Qwen 2.5:0.5b | 0.5B / Q4_K_M | 0.14s | 144.84 tok/s | ~400 MB | Extremely fast, but hallucinated historical facts (e.g., claimed Apple was founded by Jobs and John Sculley). |

### Trade-off you observed:
The benchmark clearly demonstrates the classic trade-off between model capacity (parameters) and computational efficiency. 

1. **Speed vs. Intelligence:** The smaller Qwen 0.5B model is a powerhouse of speed, generating text nearly **3.6x faster** (144.84 tokens/sec) than Llama 3.2 (40.27 tokens/sec) and loading almost instantly (0.14s). However, it completely sacrifices factual accuracy—it hallucinated that John Sculley co-founded Apple in 1976 and that Apple bought Warner Music in 2006.
2. **Resource Consumption:** Llama 3.2 (3B) requires significantly more RAM and processing time, but its response is beautifully structured into distinct contexts (fruit, tech, symbolism) and is historically accurate. 

**Conclusion:** For hardware-constrained environments or simple automation tasks, a 0.5B model offers incredible throughput, but for any task requiring logical reasoning or factual correctness, a larger model like the 3B variant is strictly necessary despite the performance overhead.

## Task 3 — VLM: local vs hosted

Image used: `sample_chart.png` (provided)
Task performed: Visual Question Answering (VQA) / OCR.

| System | Answer (short) | Speed | Cost |
|--------|----------------|-------|------|
| Local VLM (moondream) | Recognized it was a bar chart but hallucinated completely, claiming it represented "computer game performance" and failed to read the model names or numerical values. | 4.32s | free / local |
| Gemini (multimodal)   | Perfectly accurate. Stated that "Qwen2.5 0.5B" has the highest inference speed with an exact value of "98 tokens per second". | 1.35s | free tier |

**Comparison (2–3 sentences):**

The hosted Gemini model provided flawless quality with near-instant speed because it leverages massive cloud infrastructure to process fine-grained OCR tasks. The local VLM (`moondream`) successfully kept up in terms of cost (completely free and private) and raw latency by responding in just over four seconds, but it visibly fell short in visual intelligence by hallucinating an entirely incorrect context instead of reading the actual text on the chart.
