---
myst:
  html_meta:
    product-name: tt (Tenstorrent CLI), tt-cli, TT-SMI
    technology-concepts: device status, telemetry, firmware versions, device reset
    document-type: how-to
---

# Checking and Resetting Devices with `tt device`

`tt device` shows the Tenstorrent devices in your machine, reports their health, and resets them. Use it after installing or updating the stack to confirm the system sees your hardware, and before serving a model to confirm nothing else is holding the devices.

`tt device` reads its data from TT-SMI, so it needs the driver and TT-SMI that `tt update` installs. For every flag, see the [`tt device` reference](reference/device.md).

## See what is detected

```bash
tt device status
```

`status` prints one row for each chip. These are the four chips of a TT-QuietBox 2:

```text
Tenstorrent devices (driver: TT-KMD 2.11.0)
┏━━━┳━━━━━━━┳━━━━━━━━━━━━━━┳━━━━━━━━━┳━━━━━━━━┳━━━━━━━━━━━┳━━━━━━━━━┳━━━━━━┓
┃ # ┃ Board ┃ Bus ID       ┃ Temp    ┃ Power  ┃ AIClk     ┃ Voltage ┃ DRAM ┃
┡━━━╇━━━━━━━╇━━━━━━━━━━━━━━╇━━━━━━━━━╇━━━━━━━━╇━━━━━━━━━━━╇━━━━━━━━━╇━━━━━━┩
│ 0 │ p300c │ 0000:01:00.0 │ 33.2 °C │ 13.0 W │ 800.0 MHz │ 0.73 V  │ True │
│ 1 │ p300c │ 0000:02:00.0 │ 34.3 °C │ 12.0 W │ 800.0 MHz │ 0.72 V  │ True │
│ 2 │ p300c │ 0000:03:00.0 │ 31.9 °C │ 15.0 W │ 800.0 MHz │ 0.72 V  │ True │
│ 3 │ p300c │ 0000:04:00.0 │ 33.5 °C │ 13.0 W │ 800.0 MHz │ 0.73 V  │ True │
└───┴───────┴──────────────┴─────────┴────────┴───────────┴─────────┴──────┘
```

| Column | What it tells you |
| :--- | :--- |
| `#` | The device index. Other `tt device` commands take this number. |
| `Board` | The board family and variant, such as `p300c` or `n300 L`. |
| `Bus ID` | The PCIe address of the device. |
| `Temp`, `Power`, `AIClk`, `Voltage` | Live readings. They are idle values when nothing is running. |
| `DRAM` | The device memory status TT-SMI reports. `True` is healthy. |

The title line shows the driver version. If a reading is missing, the column shows `—`.

A card with two chips, such as the p300, appears as two rows. A Wormhole n300 appears as an `n300 L` row, which is the chip on the PCIe bus, and an `n300 R` row, which is the remote chip on the same card. [Hardware `tt` Recognizes](hardware.md) explains how the rows add up to a device configuration.

If no devices are found, `tt` says so and suggests running `tt update` to install the driver stack. Check that the cards are seated and powered before you update.

## Look at one device in detail

```bash
tt device info          # all devices
tt device info 0 2      # only devices 0 and 2
```

`info` shows one column for each device: board type, board ID, PCIe speed and width, DRAM state, and every firmware version TT-SMI reports. Trimmed output from the same TT-QuietBox 2:

```text
Device details
┏━━━━━━━━━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━┳━━━━━━━━━━━━━━┓
┃ field                ┃ device 0     ┃ device 1     ┃ device 2     ┃ device 3     ┃
┡━━━━━━━━━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━╇━━━━━━━━━━━━━━┩
│ board_type           │ p300c        │ p300c        │ p300c        │ p300c        │
│ board_id             │ …40c8        │ …40c8        │ …40e4        │ …40e4        │
│ bus_id               │ 0000:01:00.0 │ 0000:02:00.0 │ 0000:03:00.0 │ 0000:04:00.0 │
│ pcie_speed           │ 4            │ 4            │ 4            │ 4            │
│ pcie_width           │ 4            │ 4            │ 4            │ 4            │
│ dram_status          │ True         │ True         │ True         │ True         │
│ fw.eth_fw            │ 1.12.2       │ 1.12.2       │ 1.12.2       │ 1.12.2       │
│ fw.fw_bundle_version │ 19.15.0.0    │ 19.15.0.0    │ 19.15.0.0    │ 19.15.0.0    │
└──────────────────────┴──────────────┴──────────────┴──────────────┴──────────────┘
```

The board IDs are shortened here. Chips on the same card share a board ID, so the four chips above are two cards. Compare `fw.fw_bundle_version` across devices: they should all match. A device index that does not exist is an error that tells you the valid range.

Some fields can show `N/A`. `coords` and `tt_flash_version` do on the TT-QuietBox 2, and these are values TT-SMI did not report, not a fault.

## Use the output in scripts

Both commands accept `--json`:

```bash
tt device status --json
tt device info 0 --json
```

`status --raw` prints TT-SMI's own snapshot instead. Its layout belongs to TT-SMI and can change between versions, so use `--json` in scripts.

## Reset devices

```bash
tt device reset         # all devices
tt device reset 1       # device 1 only
```

A reset interrupts anything running on the device, so `tt` asks first:

```text
Reset ALL devices? Running workloads will be interrupted. [y/N]
```

Pass `--yes` to skip the question. In a script, with `--json`, or with no terminal attached, `tt` does not ask and refuses unless you pass `--yes`.

A reset of all four devices on a TT-QuietBox 2 prints:

```text
$ tt device reset --yes
Resetting ALL devices …
Resetting all PCI devices: [0, 1, 2, 3]
 Re-initializing boards after reset....
Reset complete (ALL devices).
```

It did not ask for a password on this TT-QuietBox 2. If your system needs elevated rights for a reset, `tt` uses the command in the `tools.sudo_command` setting. Run `tt device status` afterwards to confirm that all devices are back with `DRAM` `True`.

Reset when a device is stuck after a failed run, and after you stop a model that used the devices, for example before you start TT-Studio. Stop the model first with `tt model stop`.

## Watch the devices live

```bash
tt device top
```

`top` hands the terminal to the interactive TT-SMI interface. Press **Q** to leave it.

## If `tt` says TT-SMI is not installed

On a machine where no one has run `tt update` for your user, `status` and `info` stop with:

```text
error [TOOL_MISSING]
Required tool 'tt-smi' is not installed.
→ Run `tt update` to install the latest Tenstorrent system software.
```

`tt` uses its own copy of TT-SMI and does not use the one in `/usr/bin`. On some systems the `/usr/bin` copy is too old to run and fails with `No module named tt_umd`, so running `tt-smi` by hand does not help either.

The normal fix is `tt update`, which installs TT-SMI together with the rest of the tested stack. It changes the whole system, though: the driver, the firmware, and the system packages. On a machine that other people use, you may not be allowed to do that. In that case, install TT-SMI for your own user only and tell `tt` where it is:

```bash
uv tool install tt-smi==6.7.0
tt config set tools.override.tt-smi ~/.local/bin/tt-smi
tt device status
```

6.7.0 is the version `tt` 1.3.1 is tested with. This changes nothing outside your home directory. To go back, delete the `tools.override.tt-smi` line from your config file (`tt config path` shows where it is) and run `uv tool uninstall tt-smi`.

## If a command hangs

`status`, `info`, and `tt model list` all wait for TT-SMI. On a machine whose software is far behind the `tt` release, TT-SMI can take so long that the command seems to hang. Stop it with Ctrl-C, run `tt update --dry-run` to see what is out of date, and run `tt update` to bring the stack to the tested set. Updating can reset the devices and change the driver and firmware, so do it on a machine you are free to restart.
