---
myst:
  html_meta:
    product-name: tt (Tenstorrent CLI), tt-cli, TT-Studio, TT-QuietBox®, TT-LoudBox
    technology-concepts: model serving, web interface, command line, device management
    document-type: Explanation
---

# Operating Software

This section covers the tools you use every day to run Tenstorrent hardware: the Tenstorrent CLI, `tt`, and TT-Studio. Both start from the same catalog of models, and both serve a model on an OpenAI-compatible API endpoint. They differ in how you work with it.

| | Tenstorrent CLI (`tt`) | TT-Studio |
| :--- | :--- | :--- |
| Works from | A terminal | A web browser |
| Good for | Scripts, applications, agents, device management, automation | Trying a model, chatting, RAG, handing a model to people who do not use a terminal |
| Start with | [`tt` documentation](https://docs.tenstorrent.com/tt-cli/) | [TT-Studio](./studio/index.md) |

You do not have to choose one. `tt serve <model> --studio` deploys a model with TT-Studio, and `tt` stays your tool for device status, resets, and stopping what is running.

```{toctree}
:hidden:
:maxdepth: 2

TT-Studio <studio/index>
```
