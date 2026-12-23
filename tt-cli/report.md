---
myst:
  html_meta:
    product-name: tt (Tenstorrent CLI), tt-cli
    technology-concepts: bug report, GitHub issue, support bundle, log redaction, troubleshooting
    document-type: how-to
---

# Getting Help with `tt report`

`tt report` collects the facts that Tenstorrent usually asks for, so you do not have to find them by hand. It has two commands, for two different places to send a problem:

| Command | Where it goes | Use it for |
| :--- | :--- | :--- |
| `tt report issue` | A public issue on the [tt-cli](https://github.com/tenstorrent/tt-cli) repository on GitHub. | A bug or a rough edge in `tt` itself, when you are happy to discuss it in public. |
| `tt report bundle` | An email to Tenstorrent support, with an archive attached. | A problem with your system, where support needs logs and the details of your machine. |

Neither command sends anything on its own. You see what will be sent and press the button yourself. For every flag, see the [`tt report` reference](reference/report.md).

## File an issue

```bash
tt report issue
```

`tt` opens your browser at a new-issue form for `tenstorrent/tt-cli`. The form already has a title and an environment section. Describe what you did, what you expected, and what happened, in the space above the environment section, then check the form and submit it on github.com. `tt` only builds the link; nothing is uploaded until you submit.

The environment section is the part `tt` fills in. This is an example from a TT-QuietBox 2:

```text
- tt CLI: 1.3.1
- OS: Linux x86_64
- Python: 3.12.3
- tt-smi: golden unknown (run `tt update`), not installed
- tt-inference-server: golden v0.26.0, not installed
- driver: TT-KMD 2.11.0

| # | board | cm_fw | dm_app_fw | eth_fw | fw_bundle_version | gddr_fw |
|---|---|---|---|---|---|---|
| 0 | p300c | 0.37.0.0 | 0.31.0.0 | 1.12.2 | 19.15.0.0 | 2.16 |
```

The real section has one row for each device and more firmware columns, and it also lists any model that is being served. It does not include your hostname or any file path. The issue is public, so read the whole form before you submit it, and delete anything you do not want published.

If your machine has no browser, for example when you are connected over SSH, print the link instead and open it on another computer:

```bash
tt report issue --no-browser --title "tt serve stops after a few seconds"
```

`--title` fills in the title. With `--json`, `tt` prints the link as a JSON object and never opens a browser. With `--quiet`, it prints nothing but still opens the browser.

## Send a support bundle

```bash
tt report bundle
```

`tt` collects a bundle, which is an archive named `tt-cli-logs-<reference>.tar.gz` in the current directory, and drafts an email to Tenstorrent support around it. The bundle holds:

- your environment details,
- a TT-SMI snapshot of the devices,
- your `tt` configuration,
- the logs of `tt` and of the inference server,
- the logs of any model containers.

Tokens, API keys, passwords, private keys, and credentials in URLs are removed from the archive, from the email, and from the output. **The bundle does keep your hostname and local file paths**, so it is meant for support only. Do not attach it to a public issue.

`tt` writes the email as an `.eml` file next to the archive, with the archive attached, and opens it in your desktop mail client as a draft you can edit. The draft ends with a reference number, the paths of both files, and the name of this week's triage contact. Read it, then send it yourself. A source that is missing or broken does not stop the command: it is noted in `manifest.json` inside the archive.

| Option | What it does |
| :--- | :--- |
| `--title` | The subject of the email. `tt` asks for one if you leave it out. |
| `--output` | Where to write the archive. The `.eml` goes beside it. |
| `--no-open` | Writes the archive and the `.eml` and opens nothing. Use this on a machine with no mail client, then copy both files to another computer. |
| `--mailto` | Skips the `.eml` and opens a `mailto:` draft instead, for webmail. Attach the archive by hand. |
| `--json` | Prints the details as JSON and opens nothing. |

## Which one should I use?

Use `tt report issue` when the problem is in `tt` and nothing about your system needs to be private. Use `tt report bundle` when support needs your logs. For anything else, [raise a support request](https://tenstorrent.atlassian.net/servicedesk/customer/portal/1).
