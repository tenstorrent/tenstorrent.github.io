---
myst:
  html_meta:
    product-name: TT-Studio, TT-QuietBox®, Blackhole®
    technology-concepts: model deployment, chat, reasoning models, OpenAI-compatible API
    document-type: how-to
---

# Deploy a model and chat

This page shows how to deploy a model from the TT-Studio web interface and chat with it. If you started TT-Studio with `tt serve <model> --studio`, the model is already deployed, and you can go straight to [Chat with a model](#chat-with-a-model).

## Find your way around

The first time you open TT-Studio, a six-step tour walks you through the interface. You can skip it, and replay it later from the Help button.

![The welcome tour on the TT-Studio home page](./images/welcome-tour.png)

The menu at the top has three groups:

| Menu | Pages |
| :--- | :--- |
| Model Lifecycle | Models Deployed, Deployment History |
| Tools | Rag Management |
| Model Interaction | Apps, Chat UI |

The bar at the bottom shows the TT-Studio version, the board it detected (here `P300x2`), the model that is deployed, and the memory, CPU, and temperature of the machine.

## Deploy a model

The home page asks how you would like to deploy:

![The home page with two deployment modes](./images/home.png)

- **Solutions** deploys the full voice-agent pipeline in one step: a language model, Whisper, and SpeechT5, each on its own device.
- **Single / Multi Model Deployments** deploys one model at a time and lets you configure the hardware, which matters on boards with several devices.

Choose **Single / Multi Model Deployments**. Step 1 is **Model Selection**:

![Step 1 of the deployment, with the board TT-Studio detected](./images/model-selection.png)

TT-Studio shows the board it detected, here a `P300×2`. The list of models tells you which ones fit right now. A model that is already deployed blocks others, and the list says why, for example *Needs all 4 devices — in use by Qwen3-32B* or *Needs a free card pair*. To deploy a model that does not fit, stop the running one first (see [Manage deployed models](./manage-models.md)). Select a model, then continue to the **Final Step**, **Deploy Model**.

## Chat with a model

Open the chat from **Models Deployed**: find your model and select **Chat**. Opening the chat page directly from the address bar loses the model you chose, and the page then shows a short default context.

![An empty chat with Qwen3-32B and four example prompts](./images/chat-empty.png)

Type a message and select **Generate**, or start from one of the example prompts. The answer appears in the conversation, with the time to first token (TTFT) and the speed in tokens per second under it:

![A chat answer with TTFT and tokens per second](./images/chat-answer.png)

On this machine the model answered "What is 17 times 23?" with "17 times 23 is 391.", with a first token after 426 ms and 16.2 tokens per second.

### Model parameters

The panel on the right (the sliders icon) holds the settings for the conversation:

| Setting | What it does |
| :--- | :--- |
| System Prompt | The instruction that frames every answer. TT-Studio writes one for you, for example "You are Qwen3-32B. This instance is running on Tenstorrent hardware (P300x2)." Presets such as Pirate, Code Tutor, 3 Bullets, JSON Output, and Sarcastic replace it. Custom instructions replace the generated prompt completely. |
| Temperature | Lower values give more focused answers, higher values more creative ones. |
| Maximum Length | The most tokens in one answer. For Qwen3-32B it starts at 96K, within the model's 128K context. |
| Top P, Top K | Limit which words the model may choose from. |
| Seed | Set to 0 for a random result. The same seed reproduces the same output. |
| Thinking | Lets the model reason step by step before it answers. Turn it off for faster, more direct replies. |
| Inline Stats | Shows the statistics under every message. |

### Use the model from your own code

The model you deployed also answers on its own OpenAI-compatible endpoint, `http://localhost:20000/v1`, and through the TT-Studio gateway on port 4000. See [Use your documents and apps](./rag-and-apps.md).

If the model reasons before it answers, give each request a large enough token limit. With `max_tokens` of 400, an answer from Qwen3-32B stopped inside the reasoning. With 1500, the same question returned the answer.
