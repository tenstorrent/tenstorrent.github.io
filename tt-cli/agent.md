---
myst:
  html_meta:
    product-name: tt (Tenstorrent CLI), tt-cli, Claude Code, Tenstorrent skills
    technology-concepts: AI coding agent, Claude Code plugins, plugin marketplace, model deployment, model bring-up
    document-type: how-to
---

# Setting Up an AI Agent with `tt agent`

`tt agent` sets up [Claude Code](https://code.claude.com/docs/en/overview) with the Tenstorrent skills for what you want to do today, then starts it. The skills are Claude Code plugins from the [tenstorrent/skills](https://github.com/tenstorrent/skills) marketplace. They teach the agent how to read your machine, deploy a model on it, bring up a new model, or work on Tenstorrent code.

`tt agent` is one command. It does these steps in order:

1. Looks for Claude Code, and offers to install it if it is missing.
2. Asks what you want to do.
3. Registers the `tenstorrent/skills` marketplace with Claude Code.
4. Installs the plugins for your goal.
5. Hands the terminal to `claude`, with those plugins available.

`tt` installs only the plugins listed for the goal you pick, and nothing else. Choosing a goal is your permission for exactly those plugins. For every flag, see the [`tt agent` reference](reference/agent.md).

## Choose a goal

Run `tt agent` and answer the question:

```text
What are you looking to do today?
  a. Deploy a model on your Tenstorrent hardware
  b. Bring up a new model
  c. Actively develop
Choice [1]:
```

Answer with a letter, a number, or the goal name. Pressing Enter picks the first goal. To skip the question, name the goal on the command line:

```bash
tt agent deploy
```

| Goal | Plugins installed | What they are for |
| :--- | :--- | :--- |
| `deploy` | `tt-serve-model` | Host discovery and deployment readiness for inference on this machine. |
| `bringup` | `tt-autodebug`, `tt-model-bringup` | Staged TTNN model bring-up, plus the AutoDebug skills it requires. |
| `develop` | `tt-skills`, `tt-review-skills`, `tt-autodebug` | The skill finder, Tenstorrent code review, and AutoDebug, AutoTriage, and AutoFix. |

The interactive question needs a terminal. In a script, or with `--json` or `--quiet`, name the goal on the command line.

## See the plan first

`--dry-run` shows everything `tt agent` would do and changes nothing. This is the output on a TT-QuietBox 2 where Claude Code is not installed yet:

```text
$ tt agent deploy --dry-run
Claude Code is not installed; `tt agent` would offer to run:
  curl -fsSL https://claude.ai/install.sh | bash
Deploy a model on your Tenstorrent hardware: loading host discovery and deployment readiness for inference on this machine.
  Goal           deploy: Deploy a model on your Tenstorrent hardware
  Marketplace    tenstorrent-skills (tenstorrent/skills)
  Plugins        tt-serve-model
  Claude Code    not installed
Would run:
  $ claude plugin marketplace add tenstorrent/skills
  $ claude plugin install tt-serve-model@tenstorrent-skills
  $ claude
```

The `Would run` lines are the exact commands. If the marketplace is already registered with Claude Code, the first line is `claude plugin marketplace update tenstorrent-skills` instead, which refreshes it.

## If Claude Code is not installed

`tt agent` shows the installer command from the Claude Code documentation and asks before running it:

```text
Run it now? [y/N]
```

The installer puts the `claude` launcher in `~/.local/bin`, and needs no `sudo`. Pass `--yes` to answer yes ahead of time. With no terminal, `tt agent` stops and prints the command instead, so a script never installs software without being told to. With `--offline`, it will not download anything.

A fresh install is not on your `PATH` until you open a new shell. `tt agent` also looks in `~/.local/bin`, so it finds the new launcher right away.

## Install the plugins without starting Claude Code

```bash
tt agent deploy --no-launch
```

The plugins are installed, and `tt` prints the `claude` command to start when you are ready. This is the output on a TT-QuietBox 2 where Claude Code was not installed yet, run with `--yes` so that it did not ask before installing Claude Code (trimmed):

```text
$ tt agent deploy --no-launch --yes
Installing Claude Code native build latest…
✔ Claude Code successfully installed!
  Version: 2.1.357
  Location: ~/.local/bin/claude

Deploy a model on your Tenstorrent hardware: loading host discovery and
deployment readiness for inference on this machine.
$ claude plugin marketplace add tenstorrent/skills
Adding marketplace…SSH not configured, cloning via HTTPS: https://github.com/tenstorrent/skills.git
✔ Successfully added marketplace: tenstorrent-skills (declared in user settings)
$ claude plugin install tt-serve-model@tenstorrent-skills
✔ Successfully installed plugin: tt-serve-model@tenstorrent-skills (scope: user)

Plugins are installed. Start Claude Code with `claude`.
```

`claude plugin list` then shows `tt-serve-model@tenstorrent-skills` (version 0.2.0 here) as enabled for your user. The marketplace is cloned over HTTPS, so no GitHub SSH key is needed. Nothing outside your home directory changes, and no `sudo` is used.

Anything you put after `--` goes to `claude` unchanged:

```bash
tt agent deploy -- --resume
```

## Use the output in scripts

`--json` prints the plan and the commands that ran as one JSON document and never starts Claude Code. Because the picker is off in this mode, pass the goal:

```bash
tt agent deploy --dry-run --json
```

## Use your own copy of the skills

By default `tt agent` registers the marketplace from `tenstorrent/skills` on GitHub. To use a fork, a git URL, or a local checkout while you develop plugins, set the source once:

```bash
tt config set agent.marketplace_source /path/to/skills
```

or for one run:

```bash
TT_AGENT_MARKETPLACE=/path/to/skills tt agent develop
```

If Claude Code already has a marketplace named `tenstorrent-skills` from a different source, `tt` warns you and uses the existing one. To switch, run `claude plugin marketplace remove tenstorrent-skills`, then `tt agent` again.
