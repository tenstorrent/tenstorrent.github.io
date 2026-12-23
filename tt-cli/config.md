---
myst:
  html_meta:
    product-name: tt (Tenstorrent CLI), tt-cli
    technology-concepts: configuration file, settings, environment variables, telemetry, model cache
    document-type: how-to
---

# Changing `tt` Settings with `tt config`

`tt` keeps its own settings in one TOML file. `tt config` reads and changes that file, so you do not have to find it or edit it by hand. Most people never need to change anything: every setting has a default. Use this page when you want to move the model cache, turn off the daily update check, or change where `tt agent` gets its plugins. For every flag, see the [`tt config` reference](reference/config.md).

## See the settings

```bash
tt config list
```

This lists every setting with its effective value and where the value comes from. A fresh install on a TT-QuietBox 2 prints this (the last settings are cut):

```text
agent.marketplace_source = "tenstorrent/skills"                                     (default)
device.backend = "smi"                                                              (default)
output.pager = true                                                                 (default)
paths.hf_model_cache_directory = ""                                                 (default)
paths.preloaded_volume_directory = ""                                               (default)
paths.tt_model_cache_directory = ""                                                 (default)
telemetry.enabled = false                                                           (default)
telemetry.endpoint = "https://us.i.posthog.com/batch/"                              (default)
telemetry.flush_mode = "async"                                                      (default)
telemetry.posthog_project_key = "phc_…"                                             (default)
tools.sudo_command = "sudo"                                                         (default)
```

`(default)` means you have not set the value. A value you set shows `(set in config.toml)`, and a key `tt` does not recognize shows `(unrecognized - ignored)`. With `--json`, add `--sources` to get the same information for scripts.

Read one value:

```bash
tt config get update.check
```

Find the file:

```bash
tt config path
```

On Linux this is `~/.config/tenstorrent/config.toml`. To open the file in your editor (`$VISUAL` or `$EDITOR`), run `tt config` with no subcommand.

## Change a setting

```bash
tt config set update.check false
```

`tt config set` takes a dotted key and a value. It works out whether the value is a boolean, a number, or a string, and it keeps the comments in your file. It accepts only the documented keys, and `tools.override.<tool>`. A key it does not know is an error, so a typo cannot slip in:

```text
error [CONFIG]
Unknown config key: 'bogus.key'.
Only documented keys (and tools.override.<tool>) are accepted.
→ Run `tt config list` to see all available keys.
```

The command exits with code 9. If you add an unknown key to the file by hand, `tt config list` shows it as `(unrecognized - ignored)`.

You can also edit the file in any editor. Put a key inside its own `[table]`: TOML assigns a key added at the end of the file to the last table, not the one you meant. `tt config set` does this for you.

## Settings you may want to change

| Setting | Default | What it does |
| :--- | :--- | :--- |
| `telemetry.enabled` | `false` | Opt in to anonymous usage data. See [Telemetry](index.md#telemetry). |
| `update.check` | `true` | Once a day, `tt` looks up its newest release and mentions it on your next interactive run. `false` stops the lookup. |
| `output.pager` | `true` | Long listings, such as `tt model list`, open in `less`. `false` prints them straight out. |
| `paths.hf_model_cache_directory` | empty | Where Hugging Face weights are stored. Empty uses `HF_HOME`, or `~/.cache/huggingface`. `tt serve` mounts this same cache into the inference server, so a pulled model is not downloaded twice. |
| `paths.tt_model_cache_directory` | empty | Where compiled model artifacts go. Empty uses the XDG cache directory. |
| `paths.preloaded_volume_directory` | empty | A directory of pre-seeded inference-server volumes. Empty uses `~/data/tt-cache`. A volume is used only when the directory for that exact model, implementation, and version exists. |
| `tools.sudo_command` | `sudo` | The command `tt` uses to get privileges for a device reset or a driver install. Set it to an empty string to never use `sudo`. |
| `agent.marketplace_source` | `tenstorrent/skills` | Where [`tt agent`](agent.md) gets its plugins. |

Two more settings exist for special cases: `device.backend`, which is `smi` today, and `tools.override.<name>`, which points `tt` at a specific binary for a tool, for example `tt config set tools.override.tt-smi /usr/local/bin/tt-smi`.

Several settings can be overridden for one run with an environment variable or a flag, so you do not need to change the file:

| For one run | Overrides |
| :--- | :--- |
| `TT_NO_UPDATE_CHECK=1` or `--offline` | `update.check` |
| `--no-pager` or `TT_NO_PAGER=1` | `output.pager` |
| `TT_AGENT_MARKETPLACE=<source>` | `agent.marketplace_source` |
| `TT_TELEMETRY_DISABLED=1` | `telemetry.enabled` |

## Pick up settings added by a newer `tt`

A setting you never wrote still works: it falls back to its default. To see new settings, with their explanatory comments, in your own file, run:

```bash
tt config sync --dry-run   # list what would be added
tt config sync             # add it
```

`sync` only adds. Your values, comments, and ordering stay as they are.

## Start over

```bash
tt config reset
```

This replaces the file with a fresh, fully commented template. `tt` keeps your previous file as a `.bak` copy and prints where it is. `tt` asks first; pass `--yes` to skip the question. In a script, with `--json`, or with no terminal attached, `tt` refuses unless you pass `--yes`.
