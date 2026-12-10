---
myst:
  html_meta:
    product-name: tt (Tenstorrent CLI), tt-cli, TT-QuietBox, TT-LoudBox, Wormhole, Blackhole
    technology-concepts: device detection, device configuration, board families, model catalog
    document-type: reference
---

# Hardware `tt` Recognizes

`tt` reads the devices in your machine and turns them into one *device configuration*, such as `p300x2` or `t3k`. That name decides which models `tt model list` shows and which hardware profile `tt serve` uses. This page lists the configurations `tt` knows, how it arrives at them, and what to expect on the Tenstorrent systems we have checked.

## How `tt` reads your hardware

`tt device status` and `tt device info` take a snapshot of the devices from TT-SMI. TT-SMI reports one entry for each chip, with a letter or two after the board name, for example `p300c` or `n300 L`. Boards with two chips, such as the n300 and the p300, report the same board ID on both entries, so `tt` counts boards by unique board ID, not by entry. It then looks up the board family and the board count in the table below.

You can skip detection and name the configuration yourself:

```bash
tt model list --hw p300x2
tt serve Qwen3-32B --device p300x2
```

## Device configurations

| Boards detected | Device configuration | Chip family |
| :--- | :--- | :--- |
| 1 × e150 | `e150` | Grayskull |
| 1 × n150 | `n150` | Wormhole |
| 4 × n150 | `n150x4` | Wormhole |
| 1 × n300 | `n300` | Wormhole |
| 4 × n300 | `t3k` | Wormhole |
| 1 × p100 | `p100` | Blackhole |
| 1 × p150 | `p150` | Blackhole |
| 4 × p150 | `p150x4` | Blackhole |
| 8 × p150 | `p150x8` | Blackhole |
| 1 × p300 | `p300` | Blackhole |
| 2 × p300 | `p300x2` | Blackhole |
| One Wormhole Galaxy chassis (32 chips) | `galaxy` | Wormhole |
| One Blackhole Galaxy chassis (32 chips) | `blackhole_galaxy` | Blackhole |

A Galaxy chassis reports all 32 chips under one board ID, so `tt` counts its chips instead of its boards. If only some of a Galaxy's chips are detected, `tt` does not guess: it asks you to pass `--device`. The table comes from `tt` 1.3.1.

## Tenstorrent systems

| System | Boards inside | Device configuration |
| :--- | :--- | :--- |
| TT-QuietBox 2 (Blackhole) | 2 × p300 cards, 4 chips | `p300x2` |
| TT-QuietBox (Blackhole) | 4 × p150 | `p150x4` |
| TT-QuietBox (Wormhole) | 4 × n300 | `t3k` |
| TT-LoudBox (Wormhole) | 4 × n300 cards, 8 chips | `t3k` |
| TT-LoudBox (Blackhole) | 8 × p150 | `p150x8` |

The rows for TT-QuietBox 2 and TT-LoudBox (Wormhole) were checked on real machines. The other three rows follow the same table and the [Deploy LLMs](deploy-llms.md) page; they were not checked on hardware for this page.

### TT-QuietBox 2 (Blackhole)

On a TT-QuietBox 2, `tt device status` lists four `p300c` entries. They are two p300 cards with two chips each, so you see two different board IDs. `tt` detects the configuration as `p300x2`.

A `p300x2` can also run models published for four single `p150` boards (`p150x4`). `tt model info <model>` shows this as "served as p300x2". Models built for one `p150` chip run on one chip of the box at a time, and `tt model list` shows them with the note "single-chip model; studio runs it on one chip of the board".

### TT-LoudBox (Wormhole)

A TT-LoudBox with Wormhole has four n300 cards. TT-SMI lists eight chips: four `n300 L` chips, which sit on the PCIe bus, and four `n300 R` chips, which are reached through their `L` partner and report no PCIe link of their own. `lspci -d 1e52:` shows four devices, one for each card, and `/dev/tenstorrent/` has four entries, `0` to `3`. Four boards of the n300 family give the `t3k` configuration.

:::{note}
On a machine whose software is much older than the `tt` release (for example TT-KMD 2.8.0 and a TT-SMI that was installed with an earlier installer), `tt device status`, `tt device info`, and `tt model list` can hang while `tt` waits for TT-SMI. If that happens, stop the command with Ctrl-C and run `tt update --dry-run` to see what is out of date, then `tt update` to bring the stack to the tested set. `tt model list --hw t3k` skips detection, so it is worth trying until the stack is current.
:::

## Check what `tt` sees

```bash
tt device status        # live telemetry for each chip
tt device info          # board revision, firmware versions
tt model list           # models for the configuration tt detected
tt model list --all     # models for every configuration
```

If the configuration is not the one you expect, run `tt report bundle` and send the bundle to Tenstorrent support. It includes the TT-SMI snapshot that `tt` used.
