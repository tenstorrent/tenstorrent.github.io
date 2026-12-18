---
myst:
  html_meta:
    product-name: TT-QuietBox Blackhole®, Blackhole® AI Processor
    technology-concepts: featured models, LLM inference, tt serve, benchmarks, quantization
    document-type: Reference
---

```{eval-rst}
:orphan:
```

```{raw} html
:file: featured-models/style.html
```

# TT-QuietBox 2 Featured Models

Model support for the TT-QuietBox<sup>®</sup> 2 (Blackhole<sup>®</sup>) is being updated daily. These are a few models we'd recommend trying out.

## Get started

These models run through the Tenstorrent CLI. The [install guide](../../../getting-started/README.md) and [Serve Models](../../../getting-started/serve-models.md) cover the steps in detail. For convenience, what you need is in this guide. A new TT-QuietBox 2 ships with `tt` already installed, so you can skip the first line in this step.

```bash
uv tool install tenstorrent
tt update
```

In general, run `tt model serve <model>` to download a model and serve it on your machine on port 20000.

:::{note}
If a download asks you to sign in to Hugging Face, run `tt model login`.
:::

## Qwen4-35B-A3B

```{raw} html
<div class="tt-fm-chips"><span>Apache 2.0 license</span><span>Text and image to Text</span></div>
```

[Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B) is an open model from Alibaba's Qwen team with 35 billion parameters, of which 3 billion are active for each token, built for long-running agent work and a native 1,048,576-token context. This build is tuned for TT-QuietBox 2 with 4-bit expert layers and 8-bit attention, output and vision layers (see Quantization details below). It supports 8 concurrent users at the model's full 1,048,576-token context.

**Recommended for:** coding and research agents that run many steps, very long documents and whole codebases, and fast replies for a single user.

(qwen4-35b-a3b-quickstart)=
### Quickstart

Run the following commands. After the weights are downloaded, expect about 10 seconds for the model to be ready.

```bash
tt model serve moconnor/qwen4-35b-a3b-qb2-regen
tt launch qwencode
```

- **`tt model serve`** starts the model as an OpenAI-compatible server at http://127.0.0.1:20000, with its defaults of 8 users, a 1,048,576-token context, multi-token prediction (MTP) speculative decoding and image input on. The first run fetches about 42 GB of weights.
- **`tt launch qwencode`** opens [Qwen Code](https://github.com/QwenLM/qwen-code), a coding agent that runs in your terminal, already connected to the server. Qwen Code is a separate install: with Node.js 22 or newer, run `npm install -g @qwen-code/qwen-code` once.
- **Requirements.** The Tenstorrent kernel-mode driver (TT-KMD) 2.11.0 or newer, at least 32 GiB of host RAM, and about 43 GB of free disk for the weights.
- Run `tt model stop moconnor/qwen4-35b-a3b-qb2-regen` to release all four chips. Then run `tt device reset` before you serve another model.

(qwen4-35b-a3b-key-numbers)=
### Key numbers

```{raw} html
:file: featured-models/qwen4-35b-a3b/stats.html
```

A token is the unit of text a model reads and writes, usually a short word or part of a word. Context is how many tokens a model can keep in view at once, counting your prompt, any files or history you include, and its reply.

(qwen4-35b-a3b-accuracy)=
### Accuracy

The following are some common evals that we run on Tenstorrent model implementations, compared to the results that the model lab published, or to a reference score where the lab published none.

```{raw} html
:file: featured-models/qwen4-35b-a3b/accuracy.html
```

This build also passes 61 of 61 Exacto tool-calling checks and 16 of 16 JSON schema checks, finds 5 of 5 needles in a 256,000-token prompt and 3 of 3 at 527,000 and 1,048,576 tokens, and scores a vision-tower PCC (Pearson correlation coefficient) of 0.999766 against the 32-bit reference.

(qwen4-35b-a3b-speed)=
### Speed

How fast a model feels depends on how much you give it to read (the size of the prompt) and how many people are using it (number of users). We measured both by plotting time to first token, time for a full reply, prompt reading speed and output speed across prompts from 128 tokens up to the context limit, for one and eight users or subagents sending requests at the same moment.

```{raw} html
:file: featured-models/qwen4-35b-a3b/speed.html
```

**Why are the prompt-reading lines so close?** Prompt reading is shared. The system reads up to about 14,400 prompt tokens per second in total, split among everyone sending at that moment.

**Why is output speed so jumpy?** To go faster, the model drafts several tokens ahead and keeps the ones that pass a check. How often the draft is right changes with the content, so output speed moves by tens of percent from one prompt to the next.

**Why does the 8-user line fall?** Prompt reading is shared, so with long prompts the eight replies are not written all at once. They are spread across the time it takes to read all eight prompts.

(qwen4-35b-a3b-full-results)=
### Full results

```{raw} html
:file: featured-models/qwen4-35b-a3b/results.html
```

(qwen4-35b-a3b-how-we-measured)=
### How we measured

- **System.** One TT-QuietBox 2 running:
  -  `moconnor/qwen4-35b-a3b-qb2-regen`, a self-contained bare-metal bundle (tt-lab engine)
  -  on its default profile: 8 users, 1,048,576 tokens of context, MTP speculative decoding with 3 draft tokens, image input on.
  -  Firmware 19.15.0.0, all four chips at 1,350 MHz.
- **Accuracy.** The first four rows come from the package's own release checks. The last two are one run per benchmark through the server's chat endpoint: IFBench (300 prompts) scored by the AllenAI verifier with loose scoring, and LiveCodeBench v6 (175 problems dated 2025 Jan to Apr) with each solution run against the benchmark's tests. One sample per item, seeded per item. These two rows were measured on an earlier build of this package than the speed sweep.
- **Speed.** A client that sends the same requests as `vllm bench serve`, against the same server. Prompts are random tokens, every reply is exactly 128 tokens, and the model always picks its most likely next token. Every prompt is unique, so nothing is reused from an earlier request. One user: 3 requests after 1 warm-up request. Eight users: 8 requests sent at the same moment. Prompts were sent as text, and the server counted about 2.3 percent more tokens than the nominal size, so the longest prompt is 1,019,744 nominal tokens to keep the server's count under the 1,048,576-token context. Random tokens are a hard case for a speculative decoder, so decode speed on natural text can differ.
- **What the columns mean.** Time to first token runs from sending a request to the first piece of the reply, averaged over requests. Prompt reading speed is the prompt tokens from all users, divided by the time the system spent reading prompts. Output speed per user is the reply tokens after the first, divided by the time between the first and last token, averaged over requests. Output speed, all users is the reply tokens from all users, divided by the time during which any reply was being written. Time spent reading prompts is not counted. Time for a full reply runs from sending a request to its last token, averaged over requests.

(qwen4-35b-a3b-quantization-details)=
### Quantization details

Quantization stores a model's weights with fewer bits, so the model takes less memory and runs faster. Bits per weight is the average number of bits used to store each number.

| Part of the model | Stored as | Bits per weight |
| --- | --- | --- |
| Routed expert layers (256 experts, 8 used per token) | 4-bit | 4.50 |
| Dense layers, the shared expert, linear-attention and sparse-attention layers, and the output layer | 8-bit | 8.50 |
| Draft layers, which write several tokens ahead | 8-bit | 8.50 |
| Vision encoder, which reads images | 8-bit | 8.50 |
| Expert routers, token embeddings and normalization | 16-bit, unchanged | 16 |

- **Format.** Tenstorrent chips use a number format called block floating point (BFP). Every 16 numbers share one 8-bit exponent, which sets their common scale, and each number keeps 4 or 8 bits of its own. The shared exponent adds half a bit per weight, which is why 4-bit comes to 4.5 bits per weight and 8-bit to 8.5. The two formats are called BFP4 and BFP8. The build does not state an average over the whole language model.
- **Method.** Each weight is rounded to the nearest value the format can hold, straight from the original 16-bit weights. No calibration data is used.
- **Conversation cache.** The key-value cache is stored at 8-bit, with sums accumulated at 32-bit.
- **N-gram table.** The model's 20-billion-parameter n-gram embedding table is stored at 8-bit in host memory, 21.76 GB, which is why the host needs at least 32 GiB of RAM.

Sources: the published GPQA Diamond score, model size, context length and Apache 2.0 license come from [Qwen's model card](https://huggingface.co/Qwen/Qwen4-35B-A3B). Image support, the requirements, the quantization figures, the first four accuracy rows and their reference scores come from [moconnor/qwen4-35b-a3b-qb2-regen](https://huggingface.co/moconnor/qwen4-35b-a3b-qb2-regen). The start time, speed sweep and the last two accuracy rows come from our own run.

:::{note}
Before you switch to a different model, stop this one with `tt model stop moconnor/qwen4-35b-a3b-qb2-regen`, then run `tt device reset` to prepare the system for the next model. The reset takes about a minute and does not restart the system.
:::

## Qwen3.8-27B

```{raw} html
<div class="tt-fm-chips"><span>Apache 2.0 license</span><span>Text and image to Text</span></div>
```

[Qwen3.8-27B](https://huggingface.co/Qwen/Qwen3.8-27B) is an open model from Alibaba's Qwen team, built for coding, research, and long tasks where the model plans its own steps and calls tools along the way. This build is tuned for TT-QuietBox 2 with about 5.48-bit quantization (see Quantization details below). It supports 16 concurrent users at the model's full 262,144-token context.

**Recommended for:** coding agents, long documents and large codebases, and small teams sharing one server or a single user fanning out agents.

(qwen3-8-27b-quickstart)=
### Quickstart

Run the following commands. After the weights are downloaded, expect around 90 seconds for the model to be ready.

```bash
tt model serve moconnor/qwen3.8-27b-qb2-regen
tt launch qwencode
```

- **`tt model serve`** starts the model as an OpenAI-compatible server at http://127.0.0.1:20000, with its defaults of 16 users and a 262,144-token context and reply. The first run fetches the weights.
- **`tt launch qwencode`** opens [Qwen Code](https://github.com/QwenLM/qwen-code), a coding agent that runs in your terminal, already connected to the server. Qwen Code is a separate install: with Node.js 22 or newer, run `npm install -g @qwen-code/qwen-code` once.
- Run `tt model stop moconnor/qwen3.8-27b-qb2-regen` to release all four chips. Then run `tt device reset` before you serve another model.

(qwen3-8-27b-key-numbers)=
### Key numbers

```{raw} html
:file: featured-models/qwen3.8-27b/stats.html
```

(qwen3-8-27b-accuracy)=
### Accuracy

The following are some common evals that we run on Tenstorrent model implementations, compared to the results that the model lab published.

```{raw} html
:file: featured-models/qwen3.8-27b/accuracy.html
```

This build also scores a vision-overlay PCC (Pearson correlation coefficient) of 0.999225 against the 32-bit reference, and completed 62 of 62 tool calls with no hangs in a long-context agentic stress test at 179,000 to 232,000 tokens.

(qwen3-8-27b-speed)=
### Speed

How fast a model feels depends on how much you give it to read (the size of the prompt) and how many people are using it (number of users). We measured both by plotting time to first token, time for a full reply, prompt reading speed and output speed across prompts from 128 tokens up to the context limit, for one and eight users or subagents sending requests at the same moment.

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

- **System.** One TT-QuietBox 2 running:
  -  `moconnor/qwen3.8-27b-qb2-regen`, a self-contained bare-metal bundle (qwen-tt engine)
  -  on its default profile: 16 users, 262,144 tokens of context and reply.
  -  Firmware 19.15.0.0, all four chips at 1,350 MHz.
- **Accuracy.** One run per benchmark through the server's chat endpoint: IFBench (300 prompts) scored by the AllenAI verifier with loose scoring, and LiveCodeBench v6 (175 problems dated 2025 Jan to Apr) with each solution run against the benchmark's tests. One sample per item, seeded per item.
- **Speed.** A client that sends the same requests as `vllm bench serve`, against the same server. Prompts are random tokens, every reply is exactly 128 tokens, and the model always picks its most likely next token. Every prompt is unique, so nothing is reused from an earlier request. One user: 3 requests after 1 warm-up request. Eight users: 8 requests sent at the same moment. The longest prompt is 261,888 tokens, so that prompt plus reply fits in the context. Random tokens are a hard case for a speculative decoder, so decode speed on natural text can differ.
- **What the columns mean.** The same definitions as for Qwen4-35B-A3B above.

(qwen3-8-27b-quantization-details)=
### Quantization details

| Part of the model | Stored as | Bits per weight |
| --- | --- | --- |
| Feed-forward layers and linear-attention layers | 4-bit | 4.50 |
| Attention layers and the output layer | 8-bit | 8.50 |
| Token embeddings, normalization and other small parts | 16-bit and 32-bit, unchanged | 16 / 32 |
| Whole language model | Mixed | 5.48 |
| Draft model, which writes several tokens ahead | 8-bit | 8.50 |
| Vision encoder, which reads images | 8-bit | 8.50 |

- **Compared with GGUF.** At 5.48 bits per weight, the whole language model sits between GGUF Q4_K_M (4.89) and Q5_K_M (5.70). GGUF is the file format used by llama.cpp, and those are the values it publishes for Llama 3.1 8B, a different model, so treat them as reference points. Bits per weight measures size, not quality.
- **Format.** Block floating point (BFP), as described under Qwen4-35B-A3B.
- **Method.** Each weight is rounded to the nearest value the format can hold, straight from the original 16-bit weights. No calibration data is used, so there is no importance matrix (imatrix), AWQ or GPTQ step.
- **Conversation cache.** The cache that holds the conversation so far, called the key-value cache, is stored at 4-bit by default. That makes it 3.56 times smaller than at 16-bit. The build tooling also supports an 8-bit cache.
- **Arithmetic.** Values passed between layers are 16-bit, and sums are accumulated at 32-bit before they are stored. The running state of the linear-attention layers stays at 32-bit and is not quantized.

Sources: the published scores and Apache 2.0 license come from [Qwen's model card](https://huggingface.co/Qwen/Qwen3.8-27B). Image support, the quantization figures and the first five accuracy rows come from [moconnor/qwen3.8-27b-qb2-regen](https://huggingface.co/moconnor/qwen3.8-27b-qb2-regen). GGUF reference values come from the [llama.cpp quantization guide](https://github.com/ggml-org/llama.cpp/blob/master/tools/quantize/README.md). The user limit, context per user, start time, speed sweep and the last two accuracy rows come from our own run.

:::{note}
Before you switch to a different model, stop this one with `tt model stop moconnor/qwen3.8-27b-qb2-regen`, then run `tt device reset` to prepare the system for the next model. The reset takes about a minute and does not restart the system.
:::

## Gemma 4 31B

```{raw} html
<div class="tt-fm-chips"><span>Apache 2.0 license</span><span>Text and image to Text</span></div>
```

[Gemma 4 31B](https://huggingface.co/google/gemma-4-31B-it) is an open model from Google DeepMind, built for reasoning, coding, agentic workflows and image understanding. This build is tuned for TT-QuietBox 2 with about 5.79-bit quantization across its linear layers (see Quantization details below). It supports 8 concurrent users at the model's full 262,144-token context.

**Recommended for:** general assistant and coding work that includes images, very long documents, and small teams sharing one server.

(gemma-4-31b-quickstart)=
### Quickstart

Run the following commands.  

```bash
tt model serve moconnor/gemma4-31b-qb2-regen
tt launch hermes
```

- The first command starts the model as an OpenAI-compatible server at http://127.0.0.1:20000 with its defaults of 8 users and a 262,144-token context and reply, and fetches the weights on the first run.
- The second opens Hermes Agent, a coding agent that runs in your terminal, already connected to it.
- - Note: Hermes Agent is a separate install; `tt launch list` shows whether it is available on your machine.

Run `tt model stop moconnor/gemma4-31b-qb2-regen` to release all four chips.


(gemma-4-31b-key-numbers)=
### Key numbers

```{raw} html
:file: featured-models/gemma4-31b/stats.html
```

(gemma-4-31b-accuracy)=
### Accuracy

The following are some common evals that we run on Tenstorrent model implementations, compared to the results that the model lab published.

```{raw} html
:file: featured-models/gemma4-31b/accuracy.html
```

This build also passes 20 of 20 tool-choice modes and 60 of 61 Exacto compliance checks, and scores a vision-tower PCC (Pearson correlation coefficient) of 0.998277 against the 32-bit reference.

(gemma-4-31b-speed)=
### Speed

How fast a model feels depends on how much you give it to read (the size of the prompt) and how many people are using it (number of users). We measured both by plotting time to first token, time for a full reply, prompt reading speed and output speed across prompts from 128 tokens up to the context limit, for one and eight users or subagents sending requests at the same moment.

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

- **System.** One TT-QuietBox 2 running:
  -  `moconnor/gemma4-31b-qb2-regen`, a self-contained bare-metal bundle (gemma4-tt engine)
  -  on its default profile: 8 users, 262,144 tokens of context and reply.
  -  Firmware 19.15.0.0, all four chips at 1,350 MHz.
- **Accuracy.** Each test ran through a live `serve` on a TT-QuietBox 2 with 8 users and a 163,840-token context, on the same 4-bit and 8-bit build measured here.
- **Speed.** A client that sends the same requests as `vllm bench serve`, against the same server. Prompts are random tokens, every reply is exactly 128 tokens, and the model always picks its most likely next token. Every prompt is unique. One user: 3 requests after 1 warm-up request. Eight users: 8 requests sent at the same moment. The longest prompt is 261,888 tokens, so that prompt plus reply fits in the context. Random tokens are a hard case for a speculative decoder, so decode speed on natural text can differ.
- **What the columns mean.** The same definitions as for Qwen4-35B-A3B above.

(gemma-4-31b-quantization-details)=
### Quantization details

| Part of the model | Stored as | Bits per weight |
| --- | --- | --- |
| Feed-forward layers | 4-bit (BFP4) | 4.50 |
| Attention layers and the output layer | 8-bit (BFP8) | 8.50 |
| Token embeddings | 16-bit, unchanged | 16 |
| All linear layers together | Mixed | 5.79 |

- **Format.** Block floating point (BFP), as described under Qwen4-35B-A3B: every 16 numbers share one 8-bit exponent, so 4-bit comes to 4.5 bits per weight and 8-bit to 8.5.
- **Method.** Each weight is rounded once to the nearest value the format can hold, straight from the original 16-bit weights. No calibration data is used.
- **Conversation cache.** The key-value cache is stored at 8-bit (BFP8), paged in 128-token blocks, for both the global and the sliding-window attention layers.
- **Arithmetic.** Sums are accumulated at 32-bit before they are stored.

Sources: the published scores and Apache 2.0 license come from [Google's model card](https://huggingface.co/google/gemma-4-31B-it). Image support, the quantization figures and the accuracy rows come from [moconnor/gemma4-31b-qb2-regen](https://huggingface.co/moconnor/gemma4-31b-qb2-regen). The user limit, context per user and speed sweep come from our own run.

:::{note}
Before you switch to a different model, stop this one with `tt model stop moconnor/gemma4-31b-qb2-regen`, then run `tt device reset` to prepare the system for the next model. The reset takes about a minute and does not restart the system.
:::

## Inkling-2-Mini

```{raw} html
<div class="tt-fm-chips"><span>Apache 2.0 license</span><span>Text and image to Text</span></div>
```

[Inkling-2-Mini](https://huggingface.co/thinkingmachines/Inkling-2-Mini) is an open model from Thinking Machines Lab: 26.4 billion parameters in total, 5.4 billion active per token, built for agents, tool use, coding, chat and retrieval-augmented generation, with a context of up to 1,048,576 tokens. This build serves it with vLLM, the Tenstorrent plugin and DSpark speculative decoding. It supports 32 concurrent users at the full context.

**Recommended for:** very long documents and codebases, retrieval over large collections, and many users or agents on one server.

(inkling-2-mini-quickstart)=
### Quickstart

Run the following commands. Expect about 18 minutes before the model is ready.

```bash
tt serve raahemnabeel/inkling-2-mini --profile p300x2
```

The `p300x2` profile uses all four chips for 32 users and a 1,048,576-token context; the numbers on this page were measured with it. The server listens at http://127.0.0.1:20000/v1, or the next free port, and takes `thinkingmachines/Inkling-2-Mini` as the model name in requests. The first start compiles kernels.

(inkling-2-mini-key-numbers)=
### Key numbers

```{raw} html
:file: featured-models/inkling-2-mini/stats.html
```

(inkling-2-mini-accuracy)=
### Accuracy

The following are some common evals that we run on Tenstorrent model implementations, compared to the results that the model lab published.

```{raw} html
:file: featured-models/inkling-2-mini/accuracy.html
```

(inkling-2-mini-speed)=
### Speed

How fast a model feels depends on how much you give it to read (the size of the prompt) and how many people are using it (number of users). We measured both by plotting time to first token, time for a full reply, prompt reading speed and output speed across prompts from 128 tokens up to the context limit, for one and eight users or subagents sending requests at the same moment. The 8-user series stops at 131,072 tokens; the 1,048,320-token prompt was measured for one user only.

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

- **System.** One TT-QuietBox 2 running:
  - `raahemnabeel/inkling-2-mini` (vLLM 0.26 with the Tenstorrent plugin and DSpark speculative decoding)
  - started with `tt serve` on the `p300x2` profile: 32 users, 1,048,576 tokens of context.
  - Firmware 19.15.0.0, all four chips at 1,350 MHz.
- **Accuracy.** One run per benchmark through the server's chat endpoint: GPQA Diamond (198 questions) with the simple-evals prompt, IFBench (300 prompts) scored by the AllenAI verifier with loose scoring, LiveCodeBench v6 (175 problems dated 2025 Jan to Apr) with each solution run against the benchmark's tests, and LongBench v2 (503 multiple-choice questions) with its zero-shot template, where prompts longer than 3.2 million characters were truncated to fit. One sample per item, seeded per item.
- **Speed.** A client that sends the same requests as `vllm bench serve`, against the same server. Prompts are random tokens, every reply is exactly 128 tokens, and the model always picks its most likely next token. Every prompt is unique. One user: 3 requests after 1 warm-up request. Eight users: 8 requests sent at the same moment. The longest prompt is 1,048,320 tokens for one user and 131,072 tokens for eight. Random tokens are a hard case for a speculative decoder, so decode speed on natural text can differ.
- **What the columns mean.** The same definitions as for Qwen4-35B-A3B above.

(inkling-2-mini-quantization-details)=
### Quantization details

| Part of the model | Stored as | Bits per weight |
| --- | --- | --- |
| Routed expert layers | 8-bit (BFP8), converted from the checkpoint's NVFP4 and MXFP8 weights | 8.50 |

- **Format.** Block floating point (BFP), as described under Qwen4-35B-A3B. The precision of the attention layers and the output layer is not stated.
- **Conversation cache.** The key-value cache is stored at 16-bit.

Sources: the Apache 2.0 license, acceptable-use policy and published benchmarks come from [Thinking Machines' model card](https://huggingface.co/thinkingmachines/Inkling-2-Mini). Image support, the user limit and the quantization figures come from [raahemnabeel/inkling-2-mini](https://huggingface.co/raahemnabeel/inkling-2-mini). The start time, speed sweep and accuracy rows come from our own run.

:::{note}
Before you switch to a different model, stop this one with `tt model stop raahemnabeel/inkling-2-mini`, then run `tt device reset` to prepare the system for the next model. The reset takes about a minute and does not restart the system.
:::

## More models

We add models here as we finish measuring them. To see everything that runs on your system today, run `tt model list`. See also the [TT-QuietBox 2 product page](https://tenstorrent.com/hardware/tt-quietbox#quietbox2) and the [TT-QuietBox 2 documentation](index.rst).

```{raw} html
:file: featured-models/script.html
```
