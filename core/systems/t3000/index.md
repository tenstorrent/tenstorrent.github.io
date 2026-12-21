---
myst:
  html_meta:
    document-type: Product Guide
---

# TT-LoudBox (Wormhole)

This page covers everything for the TT-LoudBox (Wormhole) workstation: its full
hardware specifications and requirements, and where to find support. Use the
page navigation on the right to jump between sections.

## Specifications, Requirements, and Setup

### Package Contents

The Tenstorrent TT-LoudBox (Wormhole) 4U/Desktop Workstation (aka T3000) system package includes:

- Tenstorrent TT-LoudBox (Wormhole) 4U/Desktop Workstation system
- C13 Power Cable, 1.8m/6ft.
- 4U Rack-Mounting Kit
- 2x QSFP-DD 400GbE Cable, 0.6m/2ft. (TW-02002 only)

### System Specifications

| Specification                     | TT-LoudBox (TW-02001)                                        | TT-LoudBox (TW-02002)                                        |
| --------------------------------- | ------------------------------------------------------------ | ------------------------------------------------------------ |
| **CPU**                           | 2x Intel® Xeon® Silver 4309Y<br />(8C/16T ea., up to 2.8 GHz, 105W, [Ark](https://ark.intel.com/content/www/us/en/ark/products/215275/intel-xeon-silver-4309y-processor-12m-cache-2-80-ghz.html)) | 2x Intel® Xeon® Silver 4309Y<br />(8C/16T ea., up to 2.8 GHz, 105W, [Ark](https://ark.intel.com/content/www/us/en/ark/products/215275/intel-xeon-silver-4309y-processor-12m-cache-2-80-ghz.html)) |
| **Memory**                        | 256GB (8x32 GB)<br />DDR4-3200 ECC RDIMM<br />(12 Slots Free) | 512GB (16x32 GB)<br />DDR4-3200 ECC RDIMM<br />(12 Slots Free) |
| **Storage**                       | 3.8 TB U.2 NVMe PCIe 4.0 x4                                  | 3.8 TB U.2 NVMe PCIe 4.0 x4                                  |
| **Tensix Processors**             | 4x Tenstorrent Wormhole™ n150s Tensix Processor              | 4x Tenstorrent Wormhole™ n300s Tensix Processor*<br />4x Warp 100 Interconnects |
| **Cables**                        | -                                                            | 2x QSFP-DD 400GbE Cable, 0.6m/2ft.                           |
| **Host System Connectivity**      | 2x RJ45 10GBase-T via Intel® X550-AT<br />5x USB 3.1 Gen 1 (5 Gbps) Type-A (2x Front, 3x Rear)<br />1x USB 3.1 Gen 1 (5Gbps) Type-C<br />1x COM<br />1x VGA<br />1x IPMI | 2x RJ45 10GBase-T via Intel® X550-AT<br />5x USB 3.1 Gen 1 (5 Gbps) Type-A (2x Front, 3x Rear)<br />1x USB 3.1 Gen 1 (5 Gbps) Type-C<br />1x COM<br />1x VGA<br />1x IPMI |
| **Tensix Processor Connectivity** | 8x QSFP-DD Active 200G (2 per card)<br />*Connects to other Wormhole Tensix Processors only.* | 8x QSFP-DD Active 200G (2 per card)<br />*Connects to other Wormhole Tensix Processors only.* |
| **Power Supply**                  | 1+1 Titanium Level PSUs<br />1200W: 100-127Vac<br />1800W-2090W: 200-240Vac<br />2200W: 220-240Vac | 1+1 Titanium Level PSUs<br />1200W: 100-127Vac<br />1800W-2090W: 200-240Vac<br />2200W: 220-240Vac* |
| **Base System**                   | [SuperMicro SuperServer SYS-740GP-TNRT](https://www.supermicro.com/en/products/system/gpu/4u/sys-740gp-tnrt) | [SuperMicro SuperServer SYS-740GP-TNRT](https://www.supermicro.com/en/products/system/gpu/4u/sys-740gp-tnrt) |
| **Operating System**              | None                                                         | None                                                         |

**200V input or higher input voltage required for TW-02002.*

**NOTE:** The MAC address and password for the BMC (baseboard management controller) can be found on labels on both the system chassis and the motherboard. A small slide-out tray with the label is hidden behind the front cover, at the bottom of the system. The label will look like this:

![](../bmclabel.png)

### Operating System Requirements

The Tenstorrent TT-LoudBox system ships without an operating system installed. We recommend installing Ubuntu 22.04 (Jammy Jellyfish) to properly use the Tenstorrent Tensix Processors.

### 4U Rack-Mounting Instructions

The Tenstorrent TT-LoudBox ships assembled for desktop use. Instructions to rack-mount the system using the included 4U rack-mounting kit are available in Chapter 2 of the Manual for the [SuperMicro SuperServer SYS-740GP-TNRT](https://www.supermicro.com/en/products/system/gpu/4u/sys-740gp-tnrt).

### QSFP-DD Connections and System Topology (TW-02002)

The Tenstorrent TT-LoudBox configuration in TW-02002 includes four Wormhole™ n300s Tensix Processors and internal Warp 100 bridges and external QSFP-DD cables that enable the Tensix Processor mesh.

![](../../aibs/wormhole/images/wh_portspec.png)

The TT-LoudBox ships with the Warp 100 bridges connected, but the two QSFP-DD cables will need to be connected by the customer. This diagram displays the system topology and how the cards are enumerated, along with where the Warp 100 bridges are connected and where the included QSFP-DD cables need to be connected. 

![](./loudbox_topology.png)

One QSFP-DD cable will need to be connected to **Port 1** on the cards in **Slots 1 and 4**.

One QSFP-DD cable will need to be connected to **Port 2** on the cards in **Slots 3 and 2**.

:::{admonition} Note on Multi-Card/Server Setups
:class: important
TT-LoudBox (Wormhole) is cabled for a mesh topology, but the cards can arrive, or come back from a firmware update, without the mesh configured. After installing the software, run `tt-topology -ls`; if it does not report `Mesh`, follow [Step 4 of Installing Tenstorrent Software](../../getting-started/README.md#step-4-wormhole-only-configure-the-mesh-topology). Wormhole cards can be configured for custom Ethernet routing. If you would like to setup a custom topology, please use the [TT-Topology command utility](https://github.com/tenstorrent/tt-topology/blob/main/README.md) for the setup of multi-card configurations.
:::

### Environment Specifications

Please visit the Tenstorrent Wormhole n150s and n300s [specification page](../../aibs/wormhole/index.md#specificationsrequirements) for environment specifications for those cards.

Please visit the [SuperMicro SuperServer SYS-740GP-TNRT](https://www.supermicro.com/en/products/system/gpu/4u/sys-740gp-tnrt) page for environment specifications for this system.

### Software Setup

The Tenstorrent CLI, `tt`, installs and updates the Tenstorrent software, operates your hardware, and serves models. The steps below are the short path to a running model. For details, see [Installing Tenstorrent Software](../../getting-started/README.md) and [Serve Models](../../getting-started/serve-models.md).

1. Install `tt` by following [Install the Tenstorrent CLI Dependencies](../../getting-started/README.md#install-the-tenstorrent-cli-dependencies) and [Step 1: Install the Tenstorrent CLI](../../getting-started/README.md#step-1-install-the-tenstorrent-cli), then confirm it runs:

    ```bash
    tt --version
    ```

2. Install the latest stable Tenstorrent firmware and system software. Enter your password when prompted, and answer **y** when `tt update` asks to confirm the firmware update:

    ```bash
    tt update
    ```

3. Bring `tt` itself up to date, then reboot:

    ```bash
    tt self update
    sudo reboot
    ```

4. After the reboot, confirm that `tt` lists one row per chip: four `n150` rows on TW-02001, or eight rows on TW-02002, an `n300 L` and an `n300 R` row for each card:

    ```bash
    tt device status
    ```

5. On TW-02002, confirm the accelerators form a mesh. If the command does not report `Mesh`, follow [Step 4 of Installing Tenstorrent Software](../../getting-started/README.md#step-4-wormhole-only-configure-the-mesh-topology):

    ```bash
    tt-topology -ls
    ```

6. Log in to Hugging Face with an [access token](https://huggingface.co/settings/tokens). Most models download their weights from the Hub, and the login is needed even for models that have no license gate:

    ```bash
    tt model login
    ```

7. See the models supported on your TT-LoudBox, then serve one with TT-Studio, replacing `<model>` with a name from the list:

    ```bash
    tt model list
    tt serve <model> --studio
    ```

    The first time you run it, `tt` fetches the latest TT-Studio release, and TT-Studio asks you to accept its terms and offers a `tt-studio` shell shortcut. When the model is ready, `tt` prints a **Web UI** address. Open it in your web browser to use the model.

    On a Wormhole system, a model can be listed and still be refused by `tt serve`. To check a model before you download anything, see [Choose a Model](../../getting-started/serve-models.md#step-1-choose-a-model).

## Support

### BMC Information

The MAC address and password for the BMC (baseboard management controller) can be found on labels on both the system chassis and the motherboard. A small slide-out tray with the label is hidden behind the front cover, at the bottom of the system. The label will look like this:

![](../bmclabel.png)

### Software Setup Support

For software setup, visit our [software setup](../../getting-started/README.md) page.

### BIOS and Hardware Support

For BIOS updates, non-Tenstorrent drivers, and other hardware support, visit the SuperMicro [product page](https://www.supermicro.com/en/products/system/gpu/4u/sys-740gp-tnrt). 

### Tenstorrent Support

For support with the Tenstorrent n150s, n300s, and related Tenstorrent software, you can visit the Tenstorrent [Discord](https://discord.gg/tvhGzHQwaj) server or contact [support@tenstorrent.com](mailto:support@tenstorrent.com) with additional questions.

## Related pages

* {doc}`Software Setup </getting-started/README>` — install the Tenstorrent software stack.
