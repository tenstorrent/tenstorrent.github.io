---
myst:
  html_meta:
    product-name: TT-QuietBox Blackhole®, Blackhole® AI Processor
    technology-concepts: featured models, LLM inference, tt serve, benchmarks, quantization, video generation
    document-type: Reference
---

```{eval-rst}
:orphan:
```

```{raw} html
:file: featured-models/style.html
```

# TT-QuietBox 2 Featured Models

These are the models we would run first on a new TT-QuietBox<sup>®</sup> 2 (Blackhole<sup>®</sup>). Each one is set up for the system and starts with a single command, so you can pick one and put it to work on your own projects.

Every number on this page was measured on a TT-QuietBox 2 with two Blackhole p300c cards (four Blackhole chips), or comes from the source named next to it.

## Get started

Three of the models here run through the Tenstorrent CLI, `tt`. Install it, then bring your system software up to date. A new TT-QuietBox 2 ships with `tt` already installed, so you can skip the first line.

```bash
uv tool install tenstorrent
tt update
```

Qwen3.8-27B and Gemma 4 31B run through `tt-model`, the command line tool of [tt-model-manager](https://github.com/tenstorrent/tt-model-manager). It is not on PyPI; install it from a clone:

```bash
git clone https://github.com/tenstorrent/tt-model-manager && cd tt-model-manager
python -m venv .venv && source .venv/bin/activate
pip install -e .
```

Either tool downloads the model and serves it on your machine on port 20000. If a download asks you to sign in to Hugging Face, where the model files are hosted, run `tt model login`, or `tt-model login` for the two `tt-model` bundles. The [install guide](../../../getting-started/README.md) and [Serve Models](../../../getting-started/serve-models.md) cover the `tt` steps in detail.

## Qwen3.8-27B

```{raw} html
<div class="tt-fm-chips"><span>Apache 2.0 license</span><span>Text and image to Text</span></div>
```

[Qwen3.8-27B](https://huggingface.co/Qwen/Qwen3.8-27B) is an open model from Alibaba's Qwen team, built for coding, research, and long tasks where the model plans its own steps and calls tools along the way. This build is tuned for TT-QuietBox 2 with about 5.48-bit quantization (see Quantization details below). It supports 16 concurrent users at the model's full 262,144-token context.

**Recommended for:** coding agents, long documents and large codebases, and small teams sharing one server or a single user fanning out agents.

(qwen3-8-27b-quickstart)=
### Quickstart

```bash
tt-model pull moconnor/qwen3.8-27b-qb2-regen --with-weights
tt-model serve moconnor/qwen3.8-27b-qb2-regen
```

The first command pulls the bundle and its pre-quantized weights. The second starts an OpenAI-compatible server at http://127.0.0.1:20000 with its defaults of 16 users and a 262,144-token context and reply. `tt-model stop moconnor/qwen3.8-27b-qb2-regen` releases all four chips. With the weights already downloaded, the model was ready 88 seconds after the serve command in our run.

(qwen3-8-27b-key-numbers)=
### Key numbers

```{raw} html
:file: featured-models/qwen3.8-27b/stats.html
```

A token is the unit of text a model reads and writes, usually a short word or part of a word. Context is how many tokens a model can keep in view at once, counting your prompt, any files or history you include, and its reply.

(qwen3-8-27b-accuracy)=
### Accuracy

```{raw} html
:file: featured-models/qwen3.8-27b/accuracy.html
```

This build also scores a vision-overlay PCC (Pearson correlation coefficient) of 0.999225 against the 32-bit reference, and completed 62 of 62 tool calls with no hangs in a long-context agentic stress test at 179,000 to 232,000 tokens.

(qwen3-8-27b-speed)=
### Speed

How fast a model feels depends on how much you give it to read and how many people are using it. We measured both: prompts from 128 tokens up to the context limit, for one user and for eight users or subagents sending requests at the same moment.

```{raw} html
:file: featured-models/qwen3.8-27b/speed.html
```

**Why do the prompt-reading lines overlap?** Prompt reading is shared. The system reads up to about 10,600 prompt tokens per second in total, split among everyone sending at that moment.

**Why is output speed so jumpy?** To go faster, the model drafts several tokens ahead and keeps the ones that pass a check. How often the draft is right changes with the content, so output speed moves by tens of percent from one prompt to the next.

**Why does the 8-user line fall?** Prompt reading is shared, so with long prompts the eight replies are not written all at once. They are spread across the time it takes to read all eight prompts.

(qwen3-8-27b-full-results)=
### Full results

```{raw} html
:file: featured-models/qwen3.8-27b/results.html
```

(qwen3-8-27b-how-we-measured)=
### How we measured

- **System.** One TT-QuietBox 2 running `moconnor/qwen3.8-27b-qb2-regen`, a self-contained bare-metal bundle (qwen-tt engine `regen-bare-metal-44f315c`, Hub revision `8cfd3dfa`, image `tt-model/qwen3.8-27b-qb2-regen:58a37428fa06`), started with `tt serve` on its default profile: 16 users, 262,144 tokens of context and reply. Firmware 19.15.0.0, all four chips at 1,350 MHz, measured 2026 Dec 02.
- **Accuracy.** One run per benchmark through the server's chat endpoint: IFBench (300 prompts) scored by the AllenAI verifier with loose scoring, and LiveCodeBench v6 (175 problems dated 2025 Jan to Apr) with each solution run against the benchmark's tests. One sample per item, seeded per item, measured on bundle revision `9b407577`; a rerun on `44f315c` is queued.
- **Speed.** A client that sends the same requests as `vllm bench serve`, against the same server. Prompts are random tokens, every reply is exactly 128 tokens, and the model always picks its most likely next token. Every prompt is unique, so nothing is reused from an earlier request. One user: 3 requests after 1 warm-up request. Eight users: 8 requests sent at the same moment. The longest prompt is 261,888 tokens, so that prompt plus reply fits in the context. Random tokens are a hard case for a speculative decoder, so decode speed on natural text can differ.
- **What the columns mean.** Time to first token runs from sending a request to the first piece of the reply, averaged over requests. Prompt reading speed is the prompt tokens from all users, divided by the time the system spent reading prompts. Output speed per user is the reply tokens after the first, divided by the time between the first and last token, averaged over requests. Output speed, all users is the reply tokens from all users, divided by the time during which any reply was being written. Time spent reading prompts is not counted. Time for a full reply runs from sending a request to its last token, averaged over requests.

(qwen3-8-27b-quantization-details)=
### Quantization details

Quantization stores a model's weights with fewer bits, so the model takes less memory and runs faster. Bits per weight is the average number of bits used to store each number.

| Part of the model | Stored as | Bits per weight |
| --- | --- | --- |
| Feed-forward layers and linear-attention layers | 4-bit | 4.50 |
| Attention layers and the output layer | 8-bit | 8.50 |
| Token embeddings, normalization and other small parts | 16-bit and 32-bit, unchanged | 16 / 32 |
| Whole language model | Mixed | 5.48 |
| Draft model, which writes several tokens ahead | 8-bit | 8.50 |
| Vision encoder, which reads images | 8-bit | 8.50 |

- **Compared with GGUF.** At 5.48 bits per weight, the whole language model sits between GGUF Q4_K_M (4.89) and Q5_K_M (5.70). GGUF is the file format used by llama.cpp, and those are the values it publishes for Llama 3.1 8B, a different model, so treat them as reference points. Bits per weight measures size, not quality.
- **Format.** Tenstorrent chips use a number format called block floating point (BFP). Every 16 numbers share one 8-bit exponent, which sets their common scale, and each number keeps 4 or 8 bits of its own. The shared exponent adds half a bit per weight, which is why 4-bit comes to 4.5 bits per weight and 8-bit to 8.5. The two formats are called BFP4 and BFP8.
- **Method.** Each weight is rounded to the nearest value the format can hold, straight from the original 16-bit weights. No calibration data is used, so there is no importance matrix (imatrix), AWQ or GPTQ step.
- **Conversation cache.** The cache that holds the conversation so far, called the key-value cache, is stored at 4-bit by default. That makes it 3.56 times smaller than at 16-bit. The build tooling also supports an 8-bit cache.
- **Arithmetic.** Values passed between layers are 16-bit, and sums are accumulated at 32-bit before they are stored. The running state of the linear-attention layers stays at 32-bit and is not quantized.

Sources: the published scores and Apache 2.0 license come from [Qwen's model card](https://huggingface.co/Qwen/Qwen3.8-27B). Image support, the quantization figures and the first five accuracy rows come from [moconnor/qwen3.8-27b-qb2-regen](https://huggingface.co/moconnor/qwen3.8-27b-qb2-regen). GGUF reference values come from the [llama.cpp quantization guide](https://github.com/ggml-org/llama.cpp/blob/master/tools/quantize/README.md). The user limit, context per user, start time, speed sweep and the last two accuracy rows come from our own run.

## Gemma 4 31B

```{raw} html
<div class="tt-fm-chips"><span>Apache 2.0 license</span><span>Text and image to Text</span></div>
```

[Gemma 4 31B](https://huggingface.co/google/gemma-4-31B-it) is an open model from Google DeepMind, built for reasoning, coding, agentic workflows and image understanding. This build is tuned for TT-QuietBox 2 with about 5.79-bit quantization across its linear layers (see Quantization details below). It supports 8 concurrent users at the model's full 262,144-token context.

**Recommended for:** general assistant and coding work that includes images, very long documents, and small teams sharing one server.

(gemma-4-31b-quickstart)=
### Quickstart

```bash
tt-model pull moconnor/gemma4-31b-qb2-regen --with-weights
tt-model serve moconnor/gemma4-31b-qb2-regen
```

The first command pulls the bundle and its pre-quantized weights. The second starts an OpenAI-compatible server at http://127.0.0.1:20000 with its defaults of 8 users and a 262,144-token context and reply. `tt-model stop moconnor/gemma4-31b-qb2-regen` releases all four chips. The start time was not measured in our run; the server was reused from an earlier start.

(gemma-4-31b-key-numbers)=
### Key numbers

```{raw} html
:file: featured-models/gemma4-31b/stats.html
```

(gemma-4-31b-accuracy)=
### Accuracy

```{raw} html
:file: featured-models/gemma4-31b/accuracy.html
```

Google lists its 89.2% math score under the label AIME 2026 (no tools). Google publishes MMLU Pro (85.2%), a different test from MMLU-100. This build also passes 20 of 20 tool-choice modes and 60 of 61 Exacto compliance checks, and scores a vision-tower PCC (Pearson correlation coefficient) of 0.998277 against the 32-bit reference.

(gemma-4-31b-speed)=
### Speed

How fast a model feels depends on how much you give it to read and how many people are using it. We measured both: prompts from 128 tokens up to the context limit, for one user and for eight users or subagents sending requests at the same moment.

```{raw} html
:file: featured-models/gemma4-31b/speed.html
```

**Why do the prompt-reading lines overlap?** Prompt reading is shared. The system reads up to about 10,800 prompt tokens per second in total, split among everyone sending at that moment.

**Why is output speed so jumpy?** This build drafts several tokens ahead with multi-token prediction and keeps the ones that pass a check. How often the draft is right changes with the content, so output speed moves by tens of percent from one prompt to the next.

**Why does the 8-user line fall?** Prompt reading is shared, so with long prompts the eight replies are not written all at once. They are spread across the time it takes to read all eight prompts.

(gemma-4-31b-full-results)=
### Full results

```{raw} html
:file: featured-models/gemma4-31b/results.html
```

(gemma-4-31b-how-we-measured)=
### How we measured

- **System.** One TT-QuietBox 2 running `moconnor/gemma4-31b-qb2-regen`, a self-contained bare-metal bundle (gemma4-tt engine commit `0412f2fb`, Hub revision `af00beeb`), started with `tt serve` on its default profile: 8 users, 262,144 tokens of context and reply. Firmware 19.15.0.0, all four chips at 1,350 MHz, measured 2026 Dec 02.
- **Accuracy.** Each test ran through a live `serve` on a TT-QuietBox 2 with 8 users and a 163,840-token context, on the same 4-bit and 8-bit build measured here.
- **Speed.** A client that sends the same requests as `vllm bench serve`, against the same server. Prompts are random tokens, every reply is exactly 128 tokens, and the model always picks its most likely next token. Every prompt is unique. One user: 3 requests after 1 warm-up request. Eight users: 8 requests sent at the same moment. The longest prompt is 261,888 tokens, so that prompt plus reply fits in the context. Random tokens are a hard case for a speculative decoder, so decode speed on natural text can differ.
- **What the columns mean.** The same definitions as for Qwen3.8-27B above.

(gemma-4-31b-quantization-details)=
### Quantization details

| Part of the model | Stored as | Bits per weight |
| --- | --- | --- |
| Feed-forward layers | 4-bit (BFP4) | 4.50 |
| Attention layers and the output layer | 8-bit (BFP8) | 8.50 |
| Token embeddings | 16-bit, unchanged | 16 |
| All linear layers together | Mixed | 5.79 |

- **Format.** Block floating point (BFP), as described under Qwen3.8-27B: every 16 numbers share one 8-bit exponent, so 4-bit comes to 4.5 bits per weight and 8-bit to 8.5.
- **Method.** Each weight is rounded once to the nearest value the format can hold, straight from the original 16-bit weights. No calibration data is used.
- **Conversation cache.** The key-value cache is stored at 8-bit (BFP8), paged in 128-token blocks, for both the global and the sliding-window attention layers.
- **Arithmetic.** Sums are accumulated at 32-bit before they are stored.

Sources: the published scores and Apache 2.0 license come from [Google's model card](https://huggingface.co/google/gemma-4-31B-it). Image support, the quantization figures and the accuracy rows come from [moconnor/gemma4-31b-qb2-regen](https://huggingface.co/moconnor/gemma4-31b-qb2-regen). The user limit, context per user and speed sweep come from our own run.

## gpt-oss-120b

```{raw} html
<div class="tt-fm-chips"><span>Apache 2.0 license</span><span>Text to Text</span></div>
```

[gpt-oss-120b](https://huggingface.co/openai/gpt-oss-120b) is OpenAI's open-weight reasoning model: 117 billion parameters in total, 5.1 billion active per token, built for reasoning and agentic developer use. This build, `blackhole-fast`, serves it with vLLM and the Tenstorrent plugin. It supports up to 32 concurrent requests, each with 131,072 tokens of context.

**Recommended for:** reasoning-heavy text tasks and agents that call tools, where no image input is needed.

(gpt-oss-120b-quickstart)=
### Quickstart

```bash
tt serve jashansinghTT/gpt-oss-120b-blackhole-fast
```

Without the `tt` CLI: `tt-model serve jashansinghTT/gpt-oss-120b-blackhole-fast`. The server listens at http://127.0.0.1:20000/v1, or the next free port, and takes `openai/gpt-oss-120b` as the model name in requests. The first start builds a cache, so the model was ready 1,685 seconds (about 28 minutes) after the command in our run.

(gpt-oss-120b-key-numbers)=
### Key numbers

```{raw} html
:file: featured-models/gpt-oss-120b/stats.html
```

(gpt-oss-120b-accuracy)=
### Accuracy

```{raw} html
:file: featured-models/gpt-oss-120b/accuracy.html
```

OpenAI's published GPQA Diamond figure does not state the reasoning level; our run used the server default.

(gpt-oss-120b-speed)=
### Speed

How fast a model feels depends on how much you give it to read and how many people are using it. We measured both: prompts from 128 tokens up to the context limit, for one user and for eight users or subagents sending requests at the same moment.

```{raw} html
:file: featured-models/gpt-oss-120b/speed.html
```

**Why do the prompt-reading lines overlap?** Prompt reading is shared. The system reads up to about 6,500 prompt tokens per second in total, split among everyone sending at that moment.

**Why does the 8-user line fall?** Prompt reading is shared, so with long prompts the eight replies are not written all at once. They are spread across the time it takes to read all eight prompts.

(gpt-oss-120b-full-results)=
### Full results

```{raw} html
:file: featured-models/gpt-oss-120b/results.html
```

(gpt-oss-120b-how-we-measured)=
### How we measured

- **System.** One TT-QuietBox 2 running `jashansinghTT/gpt-oss-120b-blackhole-fast` (image `tt-model/gpt-oss-120b-fast:42f539e33e0c`, vLLM 0.26.0.dev4 with the Tenstorrent plugin), started with `tt serve` on the `p150x4` profile: 131,072 tokens of context. Firmware 19.15.0.0, all four chips at 1,350 MHz, measured 2026 Dec 01.
- **Accuracy.** One run per benchmark through the server's chat endpoint: GPQA Diamond (198 questions) with the simple-evals prompt, IFBench (300 prompts) scored by the AllenAI verifier with loose scoring, and LiveCodeBench v6 (175 problems dated 2025 Jan to Apr) with each solution run against the benchmark's tests. One sample per item, seeded per item.
- **Speed.** A client that sends the same requests as `vllm bench serve`, against the same server. Prompts are random tokens, every reply is exactly 128 tokens, and the model always picks its most likely next token. Every prompt is unique. One user: 3 requests after 1 warm-up request. Eight users: 8 requests sent at the same moment. The longest prompt is 130,816 tokens, so that prompt plus reply fits in the context.
- **What the columns mean.** The same definitions as for Qwen3.8-27B above.

(gpt-oss-120b-quantization-details)=
### Quantization details

| Part of the model | Stored as | Bits per weight |
| --- | --- | --- |
| Expert layers | 4-bit (BFP4) | 4.50 |
| Attention layers and the output layer | 8-bit (BFP8) | 8.50 |
| Router | 8-bit (BFP8) for a single request, 16-bit for batched requests | 8.50 / 16 |

- **Format.** Block floating point (BFP), as described under Qwen3.8-27B. The original weights are published in MXFP4, a 4-bit format with a shared scale per block of 32 numbers.
- **Conversation cache.** The key-value cache is stored at 8-bit (BFP8).

Sources: the published GPQA Diamond score and Apache 2.0 license come from [OpenAI's model card](https://huggingface.co/openai/gpt-oss-120b). The quantization figures and the request limit come from [jashansinghTT/gpt-oss-120b-blackhole-fast](https://huggingface.co/jashansinghTT/gpt-oss-120b-blackhole-fast). The context, start time, speed sweep and accuracy rows come from our own run.

## Inkling-2-Mini

```{raw} html
<div class="tt-fm-chips"><span>Apache 2.0 license</span><span>Text and image to Text</span></div>
```

[Inkling-2-Mini](https://huggingface.co/thinkingmachines/Inkling-2-Mini) is an open model from Thinking Machines Lab: 26.4 billion parameters in total, 5.4 billion active per token, built for agents, tool use, coding, chat and retrieval-augmented generation, with a context of up to 1,048,576 tokens. This build serves it with vLLM, the Tenstorrent plugin and DSpark speculative decoding. It supports 32 concurrent users at the full context.

**Recommended for:** very long documents and codebases, retrieval over large collections, and many users or agents on one server.

(inkling-2-mini-quickstart)=
### Quickstart

```bash
tt serve raahemnabeel/inkling-2-mini
```

Without the `tt` CLI: `tt-model serve raahemnabeel/inkling-2-mini`. The default profile is `p300`; the numbers on this page were measured with `--profile p300x2`, which uses all four chips for 32 users and a 1,048,576-token context. The server listens at http://127.0.0.1:20000/v1, or the next free port, and takes `thinkingmachines/Inkling-2-Mini` as the model name in requests. The model was ready 1,057 seconds (about 18 minutes) after the command on its first start in our run.

(inkling-2-mini-key-numbers)=
### Key numbers

```{raw} html
:file: featured-models/inkling-2-mini/stats.html
```

(inkling-2-mini-accuracy)=
### Accuracy

```{raw} html
:file: featured-models/inkling-2-mini/accuracy.html
```

Thinking Machines publishes none of these three benchmarks for this model. It lists other tests instead, such as LongBench v2 (66.9%), GraphWalks BFS 256K (69.7%) and MRCR v2 (46.4%), which we did not run. A separate GPQA Diamond run on this build scored 85.4% with an error of 2.5, in line with ours.

(inkling-2-mini-speed)=
### Speed

How fast a model feels depends on how much you give it to read and how many people are using it. We measured both: prompts from 128 tokens up to the context limit, for one user and for eight users or subagents sending requests at the same moment. The 8-user series stops at 131,072 tokens; the 1,048,320-token prompt was measured for one user only.

```{raw} html
:file: featured-models/inkling-2-mini/speed.html
```

**Why do the prompt-reading lines overlap?** Prompt reading is shared. The system reads up to about 7,700 prompt tokens per second in total, split among everyone sending at that moment.

(inkling-2-mini-full-results)=
### Full results

```{raw} html
:file: featured-models/inkling-2-mini/results.html
```

(inkling-2-mini-how-we-measured)=
### How we measured

- **System.** One TT-QuietBox 2 running `raahemnabeel/inkling-2-mini` (image `tt-model/inkling-2-mini:6342b70a70a6`, vLLM 0.26 with the Tenstorrent plugin and DSpark speculative decoding), started with `tt serve` on the `p300x2` profile: 32 users, 1,048,576 tokens of context. Firmware 19.15.0.0, all four chips at 1,350 MHz, measured 2026 Dec 01.
- **Accuracy.** One run per benchmark through the server's chat endpoint: GPQA Diamond (198 questions) with the simple-evals prompt, IFBench (300 prompts) scored by the AllenAI verifier with loose scoring, and LiveCodeBench v6 (175 problems dated 2025 Jan to Apr) with each solution run against the benchmark's tests. One sample per item, seeded per item.
- **Speed.** A client that sends the same requests as `vllm bench serve`, against the same server. Prompts are random tokens, every reply is exactly 128 tokens, and the model always picks its most likely next token. Every prompt is unique. One user: 3 requests after 1 warm-up request. Eight users: 8 requests sent at the same moment. The longest prompt is 1,048,320 tokens for one user and 131,072 tokens for eight. Random tokens are a hard case for a speculative decoder, so decode speed on natural text can differ.
- **What the columns mean.** The same definitions as for Qwen3.8-27B above.

(inkling-2-mini-quantization-details)=
### Quantization details

| Part of the model | Stored as | Bits per weight |
| --- | --- | --- |
| Routed expert layers | 8-bit (BFP8), converted from the checkpoint's NVFP4 and MXFP8 weights | 8.50 |

- **Format.** Block floating point (BFP), as described under Qwen3.8-27B. The precision of the attention layers and the output layer is not stated.
- **Conversation cache.** The key-value cache is stored at 16-bit.

Sources: the Apache 2.0 license, acceptable-use policy and published benchmarks come from [Thinking Machines' model card](https://huggingface.co/thinkingmachines/Inkling-2-Mini). Image support, the user limit, the quantization figures and the separate GPQA Diamond run come from [raahemnabeel/inkling-2-mini](https://huggingface.co/raahemnabeel/inkling-2-mini). The start time, speed sweep and accuracy rows come from our own run.

## MiniMax H3

```{raw} html
<div class="tt-fm-chips"><span>MiniMax H3 Community License</span><span>Text to video with audio</span></div>
```

[MiniMax H3](https://huggingface.co/MiniMaxAI/MiniMax-H3) is MiniMax's video generator. It turns a text prompt, with an optional first or last frame, into a short clip with synchronized stereo audio. This build serves it on all four Blackhole chips with the lightx2v Turbo adapter at 4 denoising steps, and produces 1344 x 768 clips of 124 frames, 5.2 seconds at 24 frames per second. The weights are under the MiniMax H3 Community License, which requires an application for use in the USA, EU, UK and South Korea; the serving code is Apache 2.0.

**Recommended for:** short video clips with sound from a text prompt, one request at a time.

(minimax-h3-quickstart)=
### Quickstart

```bash
tt serve jashansinghTT/minimax-h3-blackhole
```

Without the `tt` CLI: `tt-model serve jashansinghTT/minimax-h3-blackhole`. The default profile is `p150`; the numbers on this page were measured with `--profile p300x2`, the four-chip profile that produces 124-frame clips. The server is the model's own HTTP API on port 20000, not an OpenAI-compatible chat endpoint. The first start pulls about 180 GB of weights and builds kernels: the first clip finished 2,144 seconds (about 36 minutes) after the command in our run. Later starts reuse the cache.

(minimax-h3-key-numbers)=
### Key numbers

```{raw} html
:file: featured-models/minimax-h3/stats.html
```

(minimax-h3-generation-time)=
### Generation time

One unrecorded warm-up, then 3 measured runs with seeds 1 to 3 at the package defaults. Wall time is the client round trip from request to the finished file. For seed 1 the server-side split was 42.1 s denoising, 11.2 s video decoding, 0.6 s audio and 1.5 s muxing, 76.2 s in total against 79.1 s wall time.

```{raw} html
:file: featured-models/minimax-h3/runs.html
```

(minimax-h3-how-we-measured)=
### How we measured

- **System.** One TT-QuietBox 2 running `jashansinghTT/minimax-h3-blackhole` (image `tt-model/minimax-h3:4d497bde402a`, tt-dit-server, bundle revision `5744ff71`), started with `tt serve` on the `p300x2` profile, which uses all four chips. Firmware 19.15.0.0, measured 2026 Dec 01.
- **Request.** `POST /v1/videos/generations` in `t2va` mode with a prompt and a seed. The job is polled at `/v1/videos/generations/{id}` and the mp4 with its audio track fetched from `/download`.
- **Cold start.** From the serve command to the first finished clip, including the first-boot weight pull and kernel build. The warm-up clip came back 112.0 s after the server reported ready.
- **One request at a time.** Requests queue in the server.
- **Quality.** Not scored on this page.

(minimax-h3-quantization-details)=
### Quantization details

The number formats used by this package are not published.

Sources: the license terms come from [MiniMax's model card](https://huggingface.co/MiniMaxAI/MiniMax-H3). The adapter, step count, resolution and frame count come from [jashansinghTT/minimax-h3-blackhole](https://huggingface.co/jashansinghTT/minimax-h3-blackhole). The timings come from our own run.

## More models

We add models here as we finish measuring them. To see everything that runs on your system today, run `tt model list`. See also the [TT-QuietBox 2 product page](https://tenstorrent.com/hardware/tt-quietbox#quietbox2), [all supported models](https://tenstorrent.com/developers#models) and the [TT-QuietBox 2 documentation](index.rst).

```{raw} html
:file: featured-models/script.html
```
