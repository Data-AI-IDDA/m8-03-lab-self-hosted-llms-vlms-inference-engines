# Self-Hosting Report

## Task 1 — Benchmark two local models

Same prompt for both: "Explain the difference between RAM and ROM in two sentences." Hardware used: [Insert your OS/Machine type here, e.g., Windows Laptop].

| Model | Approx size / quant | Load time (s) | Tokens/sec | RAM used | Quality note |
|-------|---------------------|---------------|------------|----------|--------------|
| qwen2.5:0.5b | 0.5B / 4-bit | 3.97s | 18.02 | Minimal | Fast, but slightly inaccurate (called ROM a hard drive). |
| llama3.2:3b  | 3B / 4-bit   | 10.35s | 6.37 | ~1.6 GB | Slower, but provided a highly accurate and clear definition. |

**Trade-off you observed (2–3 sentences):**
> The smaller 0.5B model loaded and generated text almost three times faster while using barely any noticeable memory, but it sacrificed accuracy by confusing ROM with hard drive storage. In contrast, the 3B model consumed an additional 1.6 GB of RAM and was noticeably slower at 6.37 tokens/second, but it delivered a much more technically sound and reliable answer.

## Task 3 — VLM: local vs hosted

Image used: `coins_on_desk.jpeg` (committed in this repo). Task performed: VQA (Visual Question Answering / counting objects).

| System | Answer (short) | Speed | Cost |
|--------|----------------|-------|------|
| Local VLM (moondream) | [Silent failure / No output] | ~30s | free / local |
| Gemini (multimodal)   | "There are three coins in this image." | 5-6s | free tier |

**Comparison (2–3 sentences):**

> The hosted Gemini model was significantly faster (5-6s) and perfectly accurate, highlighting the reliability of enterprise APIs. The local `moondream` model kept up in terms of cost (completely free) and data privacy, but visibly fell short on quality and speed, taking about 30 seconds before silently failing to process the image on this hardware.