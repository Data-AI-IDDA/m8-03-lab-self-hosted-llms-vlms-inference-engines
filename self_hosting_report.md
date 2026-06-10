# Self-Hosting Report

## Task 1 — Benchmark two local models

Fixed prompt used for both models:

```text
Explain in 4-5 sentences what self-hosting a language model means.
Mention one benefit and one limitation.
```

| Model          | Approx. size / quantization | Load time (first run) | Output tokens | Tokens/sec | Approx. RAM / loaded size | Quality note                                                                              |
| -------------- | --------------------------: | --------------------: | ------------: | ---------: | ------------------------: | ----------------------------------------------------------------------------------------- |
| `qwen2.5:0.5b` |                      397 MB |                 4.52s |           180 |     184.48 |                    481 MB | Very fast, but the answer was wordy and got cut off before finishing the limitation.      |
| `llama3.2:3b`  |                      2.0 GB |                 7.05s |           117 |      42.57 |                    2.9 GB | Slower, but the answer was clearer, more complete, and more directly answered the prompt. |

The smaller `qwen2.5:0.5b` model was much faster and used much less loaded memory. It generated around 184 tokens/sec, while `llama3.2:3b` generated around 43 tokens/sec. However, the smaller model's answer was less polished and was cut off near the end, while the larger model produced a more complete and useful response.

The trade-off I observed is speed and resource usage versus answer quality. The smaller model is better when latency and low memory usage matter most, while the larger model is better when answer quality and completeness matter more.

## Task 2 — Local endpoint from Python

I wrote `local_client.py` to call Ollama's OpenAI-compatible local endpoint:

```text
http://localhost:11434/v1/chat/completions
```

The script sends a chat request to `qwen2.5:0.5b`, receives the model response, and prints it. This has the same general shape as a hosted API call because the client sends an HTTP request with a model name, messages, and generation settings, then receives a response from an inference server. The main difference is that the server runs locally on my own machine instead of in a hosted provider's cloud.

Example output from `local_client.py`:

```text
Model: qwen2.5:0.5b
Response:
Local LLM inference refers to the process of using a model trained on a specific dataset to make predictions or generate output for new data points within that same dataset.
```

## Task 3 — VLM: local vs hosted

Image used: `sample_chart.png`

Question used for both models:

```text
Describe this image and mention the main visible information.
```

Gemini multimodal was attempted, but the API returned a `429 RESOURCE_EXHAUSTED` quota error. Because of that, I compared two local VLMs instead: `moondream` and `gemma3:4b`.

| Model       | Type      |  Speed | Cost                             | Quality note                                                                                                                                        |
| ----------- | --------- | -----: | -------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------- |
| `moondream` | Local VLM | 10.94s | No API cost; uses local hardware | Correctly recognized that the image is a bar chart, but the description was generic and included likely hallucinated details such as “cell phones.” |
| `gemma3:4b` | Local VLM | 54.33s | No API cost; uses local hardware | Much slower, but significantly more accurate. It read the chart title, axis labels, model names, and approximate token-per-second values.           |

The local `moondream` model was faster and lightweight, but its answer was less reliable for detailed chart understanding. `gemma3:4b` took much longer to respond, but it produced a much more useful and concrete analysis of the image. The main trade-off was speed versus visual reasoning quality: the faster local VLM gave a rough caption, while the slower local VLM extracted the actual information from the chart.

Because both models ran locally, there was no API cost and the image did not need to be sent to a hosted provider. The downside is that local inference depends heavily on my own hardware, and larger models can be noticeably slower.
