---
myst:
  html_meta:
    product-name: TT-Studio, TT-QuietBox®
    technology-concepts: RAG, knowledge base, model gateway, OpenAI-compatible API, Open WebUI
    document-type: how-to
---

# Use your documents and apps

TT-Studio can answer questions about your own documents, and it can serve the models you deploy to other applications.

## Ask questions about your documents (RAG)

Open **Tools**, **Rag Management**. The page has two parts:

![The Rag Management page](./images/rag-management.png)

- **Upload Documents to Create RAG Datasources.** Drag and drop files onto the page, or select it to browse. TT-Studio creates a datasource for each file and names it after the file.
- **Manage RAG Datasources.** A table lists each datasource with its name and the number of documents it holds, and a **Manage** column to change it.

To use a datasource, open the chat and choose it in **Select knowledge base** at the top of the page. The model then answers from your documents.

## Connect other applications

Open **Model Interaction**, **Apps**. The **Apps Marketplace** launches companion applications against the models you deployed, or helps you set up ones you already have.

![The Apps Marketplace with the model gateway](./images/apps.png)

At the top, the **Model gateway** gives every application one address to talk to:

| Field | Value |
| :--- | :--- |
| Base URL (OpenAI) | `http://127.0.0.1:4000/v1` |
| API key | Shown on the page. Copy it from there and do not share it. |
| Model used in setup guides | The deployed model, for example `Qwen3-32B` or `Qwen3-32B-thinking` |

Applications that TT-Studio launches are wired to the gateway for you. For any other tool that speaks the OpenAI API, enter the base URL and the key.

Below the gateway, a filter row sorts the applications by kind: All, Chat, Code, Automation, and Search. The page lists, for example:

| Application | Kind | Action |
| :--- | :--- | :--- |
| Open WebUI | Chat | **Launch**. A full-featured chat interface with conversation history and RAG. |
| AnythingLLM | Chat | **Launch**. Chat over your own documents with built-in RAG workspaces. |
| OpenCode | Code | **Connect**, with a setup guide. An open-source terminal coding agent. |

An application that is not installed yet shows **Not installed**.

## Call the model directly

The model has its own OpenAI-compatible endpoint, independent of the gateway:

```bash
curl http://localhost:20000/v1/models
```

This returns the model that is deployed. A model that reasons before it answers needs a large `max_tokens` in chat requests. See [Deploy a model and chat](./deploy-and-chat.md#use-the-model-from-your-own-code).
