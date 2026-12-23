---
myst:
  html_meta:
    product-name: TT-Studio, tt (Tenstorrent CLI), TT-QuietBox®, Blackhole®
    technology-concepts: web interface, model deployment, chat, RAG, OpenAI-compatible API
    document-type: Explanation
---

# TT-Studio

TT-Studio is a web application for running models on Tenstorrent hardware. You pick a model, TT-Studio deploys it on your devices, and you work with it from a browser: chat with it, give it your own documents, or connect it to other applications. The model is also available on an API endpoint, so scripts and applications can use it at the same time.

This section is written for people who operate a Tenstorrent system. It does not cover TT-Studio internals or development.

```{note}
The pages and screenshots in this section come from a TT-QuietBox 2 (four Blackhole devices, detected as `p300x2`) running `tt` 1.3.1 and TT-Studio 2.13.1, the version that `tt` 1.3.1 installs. A newer TT-Studio release can look slightly different.
```

## What you can do with it

| You want to | Go to |
| :--- | :--- |
| Install and start TT-Studio, or stop it | [Start and stop TT-Studio](./start-and-stop.md) |
| Deploy a model and talk to it | [Deploy a model and chat](./deploy-and-chat.md) |
| See what is running, read logs, stop a model | [Manage deployed models](./manage-models.md) |
| Ask questions about your own documents, or connect other applications | [Use your documents and apps](./rag-and-apps.md) |
| Fix something that does not work | [Troubleshooting](./troubleshooting.md) |

## What runs on your machine

When TT-Studio is up, these services are running. You rarely need them by name, but the ports tell you what is listening when something is wrong.

| Service | Port | What it does |
| :--- | :--- | :--- |
| Frontend | 3000 | The web interface you open in the browser |
| Backend | 8000 | The API that the web interface talks to |
| Agent | 8080 | The agent service |
| Model gateway (LiteLLM) | 4000 | One OpenAI-compatible address for all deployed models |
| ChromaDB | 8111 | Stores the documents you add for RAG |
| Inference API | 8001 | Inference service managed by TT-Studio |
| Docker control | 8002 | Internal service that controls the Docker containers. You do not use it directly |
| Your model | 20000 | The deployed model's own OpenAI-compatible endpoint |

```{toctree}
:hidden:
:maxdepth: 1

start-and-stop
deploy-and-chat
manage-models
rag-and-apps
troubleshooting
```
