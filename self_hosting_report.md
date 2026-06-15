# Self-Hosting Report

Fill in the tables with real numbers from **your** machine. Honest, small
numbers beat invented impressive ones.

## Task 1 — Benchmark two local models

Same prompt used for both models: *"Explain what a neural network is in 3 sentences."*

| Model | Approx size / quant | Load time (s) | Tokens/sec | RAM used | Quality note |
|-------|---------------------|---------------|------------|----------|--------------|
| llama3.2:3b | 3B / Q4_K_M | 12.7s | ~8 tok/s | ~1.1 GB (14.4→15.5 GB) | Followed instructions exactly — answered in 3 clean sentences |
| qwen2.5:0.5b | 0.5B / Q4_K_M | 10.7s | ~10 tok/s | ~0.7 GB (14.0→14.7 GB) | Ignored the "3 sentences" constraint, wrote 6 sentences instead |

**Trade-off you observed (2–3 sentences):**

> The smaller qwen2.5:0.5b model was slightly faster (~10 tok/s vs ~8 tok/s) and used less RAM (~0.7 GB vs ~1.1 GB), making it more efficient on limited hardware. However, it failed to follow the explicit instruction of answering in exactly 3 sentences, producing 6 sentences instead — suggesting weaker instruction-following ability. The larger llama3.2:3b model was slower and heavier but produced a more precise, well-structured response that respected the prompt constraints.

## Task 2 — Hit the local endpoint from Python

`local_client.py` sends a POST request to `http://localhost:11434/v1/chat/completions` using the `openai` Python SDK with `base_url` pointed at localhost. The model returned: *"An inference engine is a software component that uses logical rules and data to derive conclusions or solutions from the input information, often used in expert systems, knowledge management, and artificial intelligence applications."*

The key insight: this is structurally identical to a hosted Gemini or OpenAI API call. Both take a model name, a list of role/content message dicts, and return a `.choices[0].message.content` response object. The only difference is the `base_url` — the inference server runs on your laptop instead of a remote data center.

## Task 3 — VLM: local vs hosted

Image used: `sample_chart.png` (provided in repo). Task performed: VQA — *"How many bars are in this chart and what does it show?"*

| System | Answer (short) | Speed | Cost |
|--------|----------------|-------|------|
| Local VLM (moondream) | 4 bars, identified colours and approximate numbers (90, 100, 60, 27) but could not read model name labels | ~2.8s | free / local |
| Gemini 2.0 Flash (multimodal) | 4 bars, correctly named all models (Qwen2.5 0.5B, Llama 3.2 3B, Gemma 3 4B, Llama 3.1 8B) with exact tok/s values, plus added insight about model size vs speed | 6.3s | free tier |

**Comparison (2–3 sentences):**

> Moondream was significantly faster (~2.8s vs 6.3s) and runs entirely offline at zero cost, but its OCR capability was weak — it detected bar colours and rough values but failed to read the text labels identifying each model. Gemini produced a much richer answer, correctly extracting all model names, precise token-per-second values, and even drew a conclusion about the trend (smaller models = faster inference). For simple object counting or basic captioning a local VLM is sufficient, but for chart understanding that requires reading text, a hosted model with stronger OCR is clearly superior.