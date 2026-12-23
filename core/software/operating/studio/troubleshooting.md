---
myst:
  html_meta:
    product-name: TT-Studio, tt (Tenstorrent CLI), TT-QuietBox®
    technology-concepts: troubleshooting, SSH port forwarding, device reset, Hugging Face token
    document-type: troubleshooting
---

# Troubleshooting TT-Studio

Each entry below starts with what you see, then gives the cause and the fix. These were observed on a TT-QuietBox 2 with `tt` 1.3.1 and TT-Studio 2.13.1.

## The page says "TT-Studio is not running"

**What you see.** The page opens, then reports that the app cannot reach the TT-Studio server and suggests restarting it.

**Cause.** You opened TT-Studio from another computer through an SSH tunnel and forwarded only port 3000. The browser also needs the backend on port 8000. Check on the machine itself, where `curl http://localhost:3000/` and `curl http://localhost:8000/` should both answer.

**Fix.** Forward both ports and reload the page:

```bash
ssh -L 3000:localhost:3000 -L 8000:localhost:8000 <your-machine>
```

## The first run stops with `EOFError`

**What you see.** `tt serve <model> --studio` stops at the terms and conditions prompt with an `EOFError`.

**Cause.** The first run asks you to accept TT-Studio's terms and needs a terminal to answer.

**Fix.** Run the command in an interactive terminal, and read and answer the prompts yourself.

## A model does not fit: "Needs all 4 devices"

**What you see.** In the model list, models are marked *Needs all 4 devices — in use by Qwen3-32B* or *All devices in use*.

**Cause.** A deployed model holds the devices. Most models need all the devices of the board, some need a free card pair.

**Fix.** Stop the running model (see [Manage deployed models](./manage-models.md)), then deploy the other one.

## `device timeout … the device is unrecoverable`

**What you see.** The model stops while it loads its weights, with an error that ends in `TT_THROW: TIMEOUT: device timeout … the device is unrecoverable`.

**Cause.** The devices were in a bad state. On the machine where we saw this, an earlier run had stopped while it was starting.

**Fix.** Stop what is running and reset the devices, then start again:

```bash
tt model stop <model>
tt device reset --yes
```

`tt model stop` already resets the devices of a model that TT-Studio deployed. If the error stays, run the reset yourself, then deploy again.

## The model download fails with a 401 error

**What you see.** The download of the weights fails with `401` or `RepositoryNotFound`, even for a public model.

**Cause.** The Hugging Face token that `tt` found has expired. A login made through the browser (an OAuth login) produces tokens that expire, and `tt` passes the token on as it is.

**Fix.** Set a token of your own in the shell, for a read or a fine-grained token with read access, then run the command again:

```bash
export HF_TOKEN=<your-token>
```

`tt serve --dry-run` shows where `tt` takes the token from: `from the shell (HF_TOKEN)` or `from the Hugging Face login store`.

## Port 3000 is already in use

**What you see.** TT-Studio does not start, or the page shows something else.

**Cause.** Another service uses port 3000. Open WebUI, which `tt launch openwebui` starts, uses it too.

**Fix.** Stop the other service. For Open WebUI, run `tt launch stop openwebui`, which keeps its data and does not touch the model.

## A token is left on a shared machine

**Cause.** After setup, the `.env` files in `~/.tt-studio` can contain your Hugging Face token (`HF_TOKEN`).

**Fix.** When you finish on a shared machine, revoke the token on huggingface.co, then delete the `HF_TOKEN` lines from `~/.tt-studio/.env` and from `~/.tt-studio/.artifacts/tt-inference-server/.env`. To remove TT-Studio's saved settings and data completely, use `tt-studio --purge-all`.
