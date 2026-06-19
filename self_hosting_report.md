# Self-Hosting Report

All numbers are from my own machine (Windows, Ollama running locally on CPU).

---

## Task 1 — Benchmark two local models

**Prompt used for both models:**
> "Explain what a transformer neural network is in exactly two sentences."

| Model | Approx size / quant | Load time (s) | Tokens/sec | RAM used | Quality note |
|-------|---------------------|---------------|------------|----------|--------------|
| llama3.2:3b  | 3B / Q4_K_M  | 25.87s | 3.1  | [YOUR VALUE] MB | Accurate, detailed two-sentence answer covering self-attention and long-range dependencies |
| qwen2.5:0.5b | 0.5B / Q4_K_M | 5.17s | 13.1 | [YOUR VALUE] MB | Correct but shallower; slightly less precise on technical terminology |

**Trade-off observed (2–3 sentences):**

> qwen2.5:0.5b ran at 13.1 tok/s — more than 4× faster than llama3.2:3b at 3.1 tok/s —
> and used significantly less RAM due to its smaller parameter count.
> However, llama3.2:3b produced a noticeably richer answer with more precise technical
> language, correctly naming self-attention mechanisms and long-range dependency handling.
> The trade-off is classic: the 0.5B model wins on speed and resource cost,
> while the 3B model wins on answer quality — on a CPU-only machine that gap
> in speed is especially pronounced since larger models can't be GPU-accelerated.

---

## Task 2 — Local endpoint from Python

See `local_client.py`. The key insight demonstrated:

Both the hosted Gemini call and the local Ollama call use the **identical**
`client.chat.completions.create()` method signature — only `base_url` differs.



An LLM call is just an HTTP POST request carrying a JSON payload to an inference
server. Ollama deliberately implements the OpenAI Chat Completions spec so any
OpenAI-compatible client works without any code changes beyond swapping the URL.

**Sample output from local endpoint:**
> "An inference engine is a software system that uses logical rules and databases
> of known facts to deduce conclusions or inferences about a situation."
> *(response time: 10.94s on CPU)*

---

## Task 3 — VLM: local vs hosted

**Image used:** `sample_chart.png` (provided in repo — bar chart titled
"Inference Speed by Model", showing tok/s for four models).

**Question asked to moondream:** `"Describe what you see in this image."`
**Question asked to Gemini:** `"How many bars are in this chart? List each bar's label and its value."`

| System | Answer (short) | Speed | Cost |
|--------|----------------|-------|------|
| Local VLM (moondream) | Described bars but hallucinated context — called it a "smartphone efficiency chart" with wrong units (cmps/s); got the visual structure right but misread all labels | 7.28s | Free / local compute only |
| Gemini 1.5 Flash (hosted) | [YOUR VALUE after running Cell 9] | [YOUR VALUE]s | Free tier (0 USD) |

**Comparison (2–3 sentences):**

> Moondream recognized the chart type and color-coded bars correctly but hallucinated
> the subject matter entirely — it invented "smartphone efficiency" and "cmps/s" units
> instead of reading the actual axis labels and title.
> Gemini 1.5 Flash [complete after running Cell 9 — expected to correctly name all
> four models and their exact tok/s values].
> On cost both were free for this experiment, but moondream's weakness here illustrates
> the quality ceiling of a sub-2B parameter VLM: structural vision works, but accurate
> OCR and label reading on dense charts requires a significantly larger model.





