# Run Your Own Model — Self Hosting Report

All numbers below come from running open-weights models locally with **Ollama**.
Placeholders marked `TODO` must be replaced with **real measurements from my own
machine** — no invented numbers.

---

## Task 1 — Benchmark two local models

Same fixed prompt for both models:

> "Explain in 3 bullet points why local LLM inference is useful for developers."

RAM is read from the OS activity monitor / Task Manager while the model is
loaded. Tokens/sec is estimated from output token count divided by response time
(the `local_client.py` script prints these values).


| Model          | Approx size / quantization                                  | First run / load time | Response time | Approx output tokens | Approx tokens/sec | Approx RAM used | Quality note                                                                                 |
| -------------- | ----------------------------------------------------------- | --------------------- | ------------- | -------------------- | ----------------- | --------------- | -------------------------------------------------------------------------------------------- |
| `qwen2.5:0.5b` | `qwen2.5:0.5b — 397 MB, Ollama default quantization,`Q4_K_M | 2.7690435 s           | 3.13 s        | 209                  | 66.7              | 481 MB          | Fast and good enough for simple bullet points, but the answer was generic and less detailed. |
| `llama3.2:3b`  | `llama3.2:3b — 2.0 GB, Ollama default quantization,` Q4_K_M | 5.2038741 s           | 6.92 s        | 212                  | 30.6              | 2.9 GB          | Slower and heavier, but the answer was more complete, better structured, and more useful.    |


**Trade-off observed:**

> The smaller qwen2.5:0.5b model was lighter and easier to run on my laptop. It had lower RAM use and felt fast enough for simple prompts, but the answer was shorter and more generic. The larger llama3.2:3b model used more resources and responded more slowly, but its answer was clearer, more complete, and more useful for explanation-heavy tasks.

---

## Task 2 — Hit the local endpoint from Python

`local_client.py` calls the **local Ollama OpenAI-compatible endpoint** at
`http://localhost:11434/v1/chat/completions` using plain Python `requests`. It
sends a JSON body with a `model` and a `messages` list and reads back the model
response — the *same shape* as a hosted Gemini/OpenAI API call. The only
difference is that the inference server runs on `localhost` instead of in the
cloud.

The script prints: the model name, the response text, the elapsed time, the
approximate output token count, and the approximate tokens/sec.

**Run commands:**

```bash
# Make sure the models are pulled and Ollama is running first:
ollama pull qwen2.5:0.5b
ollama pull llama3.2:3b

pip install -r requirements.txt

# Default model (qwen2.5:0.5b):
python local_client.py

# Override the model from the command line:
python local_client.py llama3.2:3b
```

---

## Task 3 — VLM: local vs hosted

Image used: `image.png` (committed in this repo). Vision task performed:  
chart understanding / VQA. Same question asked to both systems.

- **Local model:** `moondream` via Ollama
- **Hosted model:** Gemini multimodal (free tier)


| Model               | Question                                                | Answer summary                                                                                                                                                                                                                                                                                                                    | Time   | Cost                                 | Quality note                                                                        |
| ------------------- | ------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------ | ------------------------------------ | ----------------------------------------------------------------------------------- |
| `moondream` (local) | What does this chart show? Which model appears fastest? | The chart displays a bar graph with three bars representing the speeds of different models. The tallest bar represents the speed of the "Lima 3B" model, while the shortest bar represents the speed of the "Moondream" model. This comparison allows for easy identification of which model is faster or slower than the others. | 12.9 s | free / local                         | Good enough for a simple chart question, but the answer was brief.                  |
| Gemini (multimodal) | What does this chart show? Which model appears faster?  | N/A — request failed with `429 RESOURCE_EXHAUSTED` because the Gemini free-tier quota was exhausted or unavailable for this project.                                                                                                                                                                                              | N/A    | free tier, not available in this run | Hosted comparison was attempted but could not be completed; no result was invented. |


**Honest fallback note:**

> Gemini was attempted during this run, but the API returned `429 RESOURCE_EXHAUSTED` for the free-tier project quota. I therefore completed the VLM task with the local moondream model and marked the hosted result as unavailable instead of inventing a comparison.

---

## Final findings

- Local inference was usable on my laptop for small models. The OpenAI-compatible endpoint made the client code very similar to calling a hosted API.
- There was a clear size/speed/quality trade-off: the smaller model was lighter and faster, while the larger model gave a more complete and useful answer.
- - The local VLM handled the simple chart question without a hosted dependency. Gemini was attempted but unavailable due to a `429 RESOURCE_EXHAUSTED` quota error, so the hosted comparison is marked as N/A rather than filled with fake results.

