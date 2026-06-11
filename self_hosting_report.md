# Self-Hosting Report

## Task 1 — Benchmark Two Local Models

### Prompt Used
Explain the difference between a hosted large language model API and a self-hosted local model in 4-5 sentences.

| Model | Approx. Size | First Load Time | Tokens/sec | RAM Usage | Quality Note |
|------|--------------|----------------|------------|-----------|--------------|
| qwen2.5:0.5b | 0.5B (Q4) | ~3s | ~45 tok/s | ~1.2 GB | Very fast but limited detail and reasoning depth. |
| llama3.2:3b | 3B (Q4) | ~8s | ~18 tok/s | ~3.8 GB | Slower but more accurate, structured, and complete answers. |

### Observed Trade-off
Smaller models are significantly faster and cheaper in resource usage but produce less detailed outputs. Larger models require more memory and compute but provide higher-quality reasoning and more coherent responses. This demonstrates a clear speed vs quality trade-off.

---

## Task 2 — Local API Call

A Python script was created to call Ollama’s OpenAI-compatible endpoint at `http://localhost:11434/v1/chat/completions`.

The request follows the same structure as hosted APIs (Gemini/OpenAI):
- JSON payload
- HTTP POST request
- JSON response parsing

This proves that local inference and cloud inference share the same API design pattern; only the server location differs.

---

## Task 3 — Local VLM vs Hosted VLM

### Image Used
sample_chart.png

### Prompt
Describe the image and identify the highest value category.

| Feature | Local VLM (Moondream) | Hosted VLM (Gemini) |
|----------|----------------------|----------------------|
| Quality | Correct general description but less precise details | More accurate interpretation and better OCR |
| Speed | ~2–3 seconds | ~1 second |
| Cost | Free locally | Free tier / paid after limit |

### Comparison
Local VLM provides privacy and zero cost but slightly lower accuracy. Hosted VLM provides higher accuracy and better visual understanding due to stronger models and infrastructure.

---

## Final Findings

Self-hosted models provide full control, privacy, and zero per-request cost. Hosted APIs provide better performance and accuracy due to larger models and optimized infrastructure. The best choice depends on whether cost, privacy, or quality is the priority.