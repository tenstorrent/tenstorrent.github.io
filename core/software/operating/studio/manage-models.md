---
myst:
  html_meta:
    product-name: TT-Studio, tt (Tenstorrent CLI), TT-QuietBox®
    technology-concepts: deployed models, container logs, deployment history
    document-type: how-to
---

# Manage deployed models

Two pages under **Model Lifecycle** show what TT-Studio is running and what it ran before.

## Models Deployed

**Models Deployed** shows your devices and the models on them:

![The Models Deployed page](./images/models-deployed.png)

- The top shows the board, here a `P300X2` with four devices on two cards. Each device is marked **IN USE** and carries the name of the model, or is idle.
- The table below lists each model with its container, the devices it uses (here `Device 00,01,02,03`), its status (`healthy` when the model answers requests), and its ports (`0.0.0.0:20000->20000/tcp`).
- Each row has the actions **API**, **Chat**, **Logs**, and **Stop**. **Chat** opens the chat page for that model.
- The first column, **Container Logs (live monitoring)**, has a **View Logs** button and the container ID.
- **Settings** at the top right changes how the table looks: which columns show (Minimal, Default, Full), the row density, how often it refreshes, and exporting the table data. It does not change the deployment.

### Stop a model

Select **Stop** on the model's row. From the terminal, `tt model stop <model>` stops the model, resets its devices, and then stops TT-Studio itself (see [Start and stop TT-Studio](./start-and-stop.md#stop-tt-studio)).

## Deployment History

**Deployment History** lists every deployment with its status, when it started and stopped, and how long it ran:

![The Deployment History page](./images/deployment-history.png)

The columns are Model Name, Device, Container Name, Status, Deployed At, Stopped At, Duration, Port, and Logs. A running model shows `Running` and *Still running*. Each row has a **See Logs** button, and **Refresh** updates the list.

## Check the same thing from the terminal

```bash
tt model ps
```

lists the models on the machine, with the container, port, devices, health, and uptime. A model that TT-Studio deployed shows `studio` in the `backend` column. `tt model ps --all` also lists stopped models.
