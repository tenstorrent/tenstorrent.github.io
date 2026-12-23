---
myst:
  html_meta:
    product-name: TT-Studio, tt (Tenstorrent CLI), TT-QuietBox®
    technology-concepts: install, first run, SSH port forwarding, device reset
    document-type: how-to
---

# Start and stop TT-Studio

You start TT-Studio with `tt`. This page covers the first run, how to check that TT-Studio is up, how to open it from another computer, and how to stop it.

## Before you start

- `tt` is installed and sees your devices. Run `tt device status` to check.
- Docker works for your user.
- The devices are free. TT-Studio uses all the devices a model needs, so stop anything that `tt serve` or `tt launch` started first. If a model is still running, `tt model ps` lists it and `tt model stop <model>` stops it.
- Port 3000 is free. Open WebUI, started with `tt launch openwebui`, also uses port 3000, so stop it first with `tt launch stop openwebui`.
- You have a Hugging Face token if the model is gated or the weights are not on disk yet. See [Troubleshooting](./troubleshooting.md) if the download fails with a 401 error.

## Start TT-Studio and deploy a model

```bash
tt serve Qwen3-32B --studio
```

The first time, `tt` installs TT-Studio for you. It installs the version that your `tt` release is pinned to (TT-Studio 2.13.1 with `tt` 1.3.1) into `~/.tt-studio`. If a newer TT-Studio release exists, the output says so.

The first run is **interactive**. Run it in a terminal where you can answer prompts:

1. TT-Studio shows its terms and conditions, and you accept them or not. The prompt needs a real terminal. If you run the command without one, for example from a script or a CI job, it stops with an `EOFError` at this prompt.
2. TT-Studio runs its setup in five phases: Checks, Configure, Services, Build, and Launch.
3. `tt` deploys the model you named and prints the address of the web interface, `http://localhost:3000`.

Later runs skip the prompts.

## Check that it is running

```bash
tt-studio --status
```

The command prints a table with the state of each service: Backend (8000), Frontend (3000), Agent (8080), ChromaDB (8111), Inference (8001), and Docker Control (8002). `tt model ps` lists the model itself. For a model that TT-Studio deployed, the `backend` column shows `studio`.

```
Served models
name       backend  container  port   devices  health   uptime
Qwen3-32B  studio   Qwen3-32B  20000  0,1,2,3  healthy  1h 35m
```

Open `http://localhost:3000` in a browser. The first time, a short tour of the interface starts. You can skip it and replay it later from the Help button.

## Open TT-Studio from another computer

If TT-Studio runs on a remote machine, forward **two** ports over SSH, not one:

```bash
ssh -L 3000:localhost:3000 -L 8000:localhost:8000 <your-machine>
```

Keep that terminal open and browse to `http://localhost:3000`. The page loads from port 3000, but the browser sends its requests to the backend on port 8000. With only port 3000 forwarded, the page opens and then reports **"TT-Studio is not running"**.

## Stop TT-Studio

```bash
tt model stop Qwen3-32B
```

This stops the model, resets the devices it used, and then stops TT-Studio:

```
Stopping Qwen3-32B via TT-Studio …

⏹  Stopping Qwen3-32B (chips 0, 1, 2, 3)
  • Stopping model 2e205c6638f5…
  • Resetting device(s) 0, 1, 2, 3…
  ✓ Model deleted and device(s) 0, 1, 2, 3 reset successfully

Stopping TT-Studio (Qwen3-32B stopped) …
...
╭─ Preserved ────────────────────────────────────────────────╮
│  Model deployments   left running (not checked)            │
│  Config & secrets    .env, saved settings (Welcome setup)  │
│  Saved data          model weights, chat history, RAG      │
│  Remove these too →  tt-studio --purge-all                 │
╰────────────────────────────────────────────────────────────╯
```

Stopping keeps your configuration, downloaded weights, chat history, and RAG documents. `tt-studio --purge-all` removes them too. It deletes saved data, so use it only when you want a clean start.

```{warning}
On a shared machine, treat TT-Studio's configuration as secret. After setup, the `.env` file in `~/.tt-studio` contained a `HF_TOKEN` line with a Hugging Face token. Revoke the token on huggingface.co when you finish, and remove the line from the file.
```
