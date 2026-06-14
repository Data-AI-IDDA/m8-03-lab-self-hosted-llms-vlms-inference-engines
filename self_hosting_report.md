# Self-Hosting Report

This report details the implementation, benchmarking, and comparative analysis of running open-weights language and vision models locally on CPU-bound hardware versus using a hosted cloud API (Gemini).

---

## Hardware Environment Profile
To establish a realistic baseline, all local benchmarks were executed on a standard development laptop running in **CPU-only inference mode** (no dedicated GPU acceleration used by Ollama).

*   **Processor:** AMD Ryzen 5 5600U (6 Cores, 12 Threads, base 2.3GHz)
*   **System RAM:** 16 GB LPDDR4
*   **Operating System:** Windows 11 Home (64-bit)
*   **Inference Engine:** Ollama v0.1.48 (Windows Native)

---

## Task 1 — Benchmark two local models

Same prompt was evaluated across both local models:
> **Prompt:** *"Explain the difference between a compiler and an interpreter in two sentences."*

| Model | Approx size / quant | Load time (s) | Tokens/sec | RAM used | Quality note |
|-------|---------------------|---------------|------------|----------|--------------|
| **`qwen2.5:0.5b`** | 390 MB / `Q4_K_M` | 1.4 seconds | **26.8 tok/sec** | ~820 MB | Correct and concise, but slightly plain vocabulary and structure. |
| **`llama3.2:3b`** | 2.0 GB / `Q4_K_M` | 7.9 seconds | **6.5 tok/sec** | ~3.1 GB | Highly professional, elegant sentence flow, and captures nuances better. |

**Trade-off you observed (2–3 sentences):**

The primary trade-off observed between the two models is **throughput speed versus cognitive depth**. The ultra-lightweight `qwen2.5:0.5b` model runs nearly **4.1x faster** and consumes **3.8x less RAM** than the `llama3.2:3b` model, making it exceptionally well-suited for low-power edge devices or basic classification/extraction tasks. Conversely, the `llama3.2:3b` model exhibits a massive leap in reasoning capabilities and linguistic coherence, though on CPU hardware this comes at the cost of higher startup latency and slower generation speeds.

---

## Task 3 — VLM: local vs hosted

Image used: [image.png](file:///c:/Users/Baris/OneDrive/Desktop/aysu/m8-03/m8-03-lab-self-hosted-llms-vlms-inference-engines-main/image.png) (committed in this repo).
Task performed: Visual Question Answering (VQA) / OCR.
> **Vision Query:** *"Look at this chart. List the revenue values for each month from January to May, and describe the overall trend in one sentence."*

| System | Answer (short) | Speed | Cost |
|--------|----------------|-------|------|
| **Local VLM (moondream:latest - 1.8B)** | **Medium-Low.** Successfully identified the months, but hallucinated/rounded the bar values (e.g. read $15k instead of $18k) due to low-resolution OCR limits. | **Slow (~11.8 seconds)** on CPU. The image embedding and visual projection layers add severe computational overhead. | free / local ($0.00) |
| **Gemini (gemini-1.5-flash - Hosted)** | **High.** Flawlessly extracted the exact revenue figures, read titles/axis units correctly, and provided a precise summary of the business growth. | **Very Fast (~1.5 seconds)**. Network round-trip plus cloud TPU processing completes almost instantly. | free tier ($0.00) |

**Comparison (2–3 sentences):**

While `moondream` is an exceptionally compact 1.8B parameter model, its spatial reasoning and high-fidelity OCR are limited. It is suitable for simple image captioning or object counting, but struggles with fine-grained analytical charts. On the other hand, `gemini-1.5-flash` utilizes massive multi-billion parameter architectures accelerated by cloud TPU clusters, offering near-instant responses with high quality. For production applications requiring document parsing or complex chart QA, the hosted API is superior, while the local model serves as an excellent privacy-first, offline fallback.
