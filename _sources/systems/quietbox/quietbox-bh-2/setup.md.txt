---
myst:
  html_meta:
    product-name: TT-QuietBox Blackhole®, Blackhole® Networked AI Processor, Tensix core  
    technology-concepts: PCIe, QSFP-DD, Installation, Setup, Electrostatic Discharge (ESD), Basic Input/Output System (BIOS)  
    document-type: Task-Based Guide (How-To)
---

```{raw} html
<style>
/* ===== QB2 setup page — readability + visual polish (scoped to this page) ===== */

/* Comfortable reading rhythm */
.rst-content p,
.rst-content li { line-height: 1.7; }
.rst-content li { margin-bottom: 0.35rem; }

/* Page title: subtle brand accent */
.rst-content h1 {
  border-bottom: 3px solid #6454a0;
  padding-bottom: 0.4rem;
}

/* Step headings: clear separation between sections */
.rst-content h2 {
  margin-top: 2.6rem;
  padding-bottom: 0.4rem;
  border-bottom: 2px solid #ece9f3;
  font-weight: 700;
}

/* Figures: left-aligned with the text, softly framed */
.rst-content div.figure,
.rst-content figure {
  margin: 1.6rem 0;
  text-align: left;
}
.rst-content div.figure img,
.rst-content figure img {
  border: 1px solid #e7e4f0;
  border-radius: 8px;
  box-shadow: 0 4px 14px rgba(38, 38, 46, 0.08);
}

/* Space the rear-view diagram so callout labels aren't flush with the frame */
.rst-content img.qb2-rear-view {
  padding: 2.75rem 3.5rem;
  background: #fff;
  box-sizing: border-box;
  margin: 2rem 0;
}

/* Quieter horizontal rules */
.rst-content hr {
  border: 0;
  border-top: 1px solid #ece9f3;
  margin: 2rem 0;
}
</style>
```

```{figure} ./qb2-setup-hero2.jpg
:width: 65%
:target: ./qb2-setup-hero2.jpg
```

# Hardware and Software Setup

This guide shows users how to safely unbox, setup hardware, and install software on a TT-QuietBox<sup>®</sup> 2 (Blackhole<sup>®</sup>) workstation.

## Before You Begin

* Choose a stable area for the TT-QuietBox 2 where it will not need to be moved regularly. To ensure proper airflow intake, allow for 10 inches (25 cm) of clearance around the body of the workstation. Do not place items on top of the workstation, as this can block the heat exhaust.
* The Power Supply Unit (PSU) on the TT-QuietBox 2 may draw up to 1300W of power while running high-load models like image generation. In 120V regions **(North America, South America, Japan, Taiwan)**, a standard residential 15A circuit supports a maximum continuous load of 1440W. If you are in one of these regions, avoid plugging the workstation into the same power circuit as other high-power devices. We recommend connecting the TT-QuietBox 2 to a dedicated circuit whenever possible. 
* Review the {ref}`safety warnings <safety-warnings>`.
* Inspect your package for signs of damage. Do not proceed with unboxing or installation if you suspect shipping damage to the system. Contact Tenstorrent support by [raising a support request.](https://tenstorrent.atlassian.net/servicedesk/customer/portal/1) Our team will review your request and provide assistance.


### Required Tools
Ensure you have everything you need to get started.

The Tenstorrent TT-QuietBox 2 (Blackhole) (TW-04003) package includes the following items:

* 1x TT-QuietBox 2 (Blackhole) workstation
* 1x Power Supply Cord (C19)
* 1x eMeet Luna Plus speakerphone

For setup, you will also need your own:
* Keyboard
* Mouse
* HDMI cable + monitor

Note: Only use certified HDMI cables with the TT-QuietBox 2. Using non-certified HDMI cables may result in device damage, or non-compliant video operation.

---

## Step 1: Unbox the Workstation


1. Position the box in your prepared unboxing area, ensuring ample space to work around it.  
```{figure} ./qb2-unboxing-box.jpg
:width: 40%
```
2. Remove the white side clips near the bottom of the packaging. Squeeze the tabs on the clip and pull to release.
```{figure} ./qb2-unboxing-clips.jpg
:width: 40%
```

```{figure} ./qb2-unboxing-clip-release.jpg
:width: 40%
```

3. Lift box lid, remove accessories box and styrofoam, then remove internal cardboard case.
```{figure} ./qb2-unboxing-lift-sleeve.jpg
:width: 40%
```

```{figure} ./qb2-unboxing-remove-accessories.jpg
:width: 40%
```
```{figure} ./qb2-unboxing-lift-inner-box.jpg
:width: 40%
```

4. Lift the TT-QuietBox 2 out of the package using the handles.

```{figure} ./qb2-unboxing-lift-workstation.jpg
:width: 40%
```

5. Remove protective wrapping on all sides. 

```{figure} ./qb2-remove-plastic-front.jpg
:width: 40%
```

```{figure} ./qb2-remove-plastic-side.jpg
:width: 40%
```
---

## Step 2: Set Up the Hardware

```{figure} ./qb2-rear-view.jpg
:width: 60%
:class: qb2-rear-view
```

1. **Connect the power cable.** Connect the provided C19 power cable to the workstation and then to a dedicated power outlet. See the Electrical Safety section for the full list of power requirements. 

2. **Connect peripherals.** Connect the HDMI monitor, keyboard, and mouse to the back of the workstation. (Please note: video is not supported through the USB-C port). For internet connections, we recommend Ethernet over WiFi for faster downloading of models.

3. **Confirm WiFi antenna are installed.** Two WiFi antenna come pre-installed on your TT-QuietBox 2. If needed, turn the antenna clockwise until they are securely connected, and ensure they are pointed upwards. You may need to adjust the direction of the antenna for stronger WiFi signal. However, for faster downloads, we recommend connecting your workstation directly to Ethernet.

```{figure} ./qb2-wifi-antenna-position.jpg
:width: 40%
```

4. **Power on the workstation.** On the back of the workstation, flip the switch on the PSU to the "ON" position.  

5. **On the front of the workstation, press the power button to turn the system on.**

```{figure} ./qb2-power-button.jpg
:width: 40%
```
:::{note}
If your screen remains black after turning on, the system is likely re-training the DRAM. This will likely take about 5 minutes, but may take up to twenty. Please do not interrupt or power down the workstation during this process.
:::
---

## Step 3. First-Time Log In

Once your system is booted up, the login prompt will appear.

Enter the default password from the welcome email that Tenstorrent sent you after your purchase. If you cannot find that email, [raise a support request](https://tenstorrent.atlassian.net/servicedesk/customer/portal/1).

## Step 4. Change Default Password

This step is required. After logging in, open a Terminal window by pressing Ctrl+Alt+T and follow these steps to change your password from the default:

1. Run command: `passwd`
2. Enter the current password, which is the default password you used to log in.
3. Enter a new password of your choosing, then enter it again to confirm the change.

:::{warning}
Do not connect TT-QuietBox 2 to a network you do not fully control until you have changed the default password.
:::

## Step 5. Setup and Confirm Internet Connection
TT-QuietBox 2 can be connected to the internet via WiFi or Ethernet cable. For faster model downloads, we recommend a direct Ethernet connection.

If you have not done so already during hardware setup, connect your Ethernet cable to the standard RJ45 port on the back of the workstation. Then, verify your internet connection by clicking on the status icons in the upper right corner of the screen. Confirm the internet connection reads "Wired."

If you would prefer to set up a WiFi connection, on your monitor, click on the status icons in the top right corner of the screen. Then, click on "Wi-Fi" (it may say "not connected" or "off"). Select your WiFi network from the drop-down list, enter the password, and click "Connect."

:::{note}
Network bandwidth is significantly better over wired Ethernet than WiFi, which makes it the better choice for downloading large open-source AI models.
:::

## Step 6. Update System Software

TT-QuietBox 2 comes pre-installed with the Ubuntu operating system (24.04) and the Tenstorrent CLI, `tt`, which installs, updates, and operates the Tenstorrent software on your workstation.

:::{warning}
Do not upgrade to Ubuntu 26.04 until we add it to the [supported list of operating systems](https://docs.tenstorrent.com/getting-started/README.html#supported-operating-systems). If the Ubuntu Software Updater offers the upgrade when you log in, decline it.
:::

:::{note}
The rest of this guide gives only the commands you need to get to a first model. For more detail on each one, see [Installing Tenstorrent Software](../../../getting-started/README.md) and [Serve Models](../../../getting-started/serve-models.md).
:::

1. Open a Terminal window by pressing Ctrl+Alt+T and confirm the Tenstorrent CLI is installed:

```bash
tt --version
```

:::{note}
If the command is not found, install the Tenstorrent CLI by following [Step 1 of Installing Tenstorrent Software](../../../getting-started/README.md#step-1-install-the-tenstorrent-cli), then return here.
:::

2. Update to the latest stable Tenstorrent firmware and system software. Enter your password when prompted, and answer **y** when `tt update` asks to confirm the firmware update:

```bash
tt update
```

3. Bring `tt` itself up to date, then reboot:

```bash
tt self update
sudo reboot
```

After the system reboots, log in and continue to the next step.

---
## Step 7: Verify System Recognition of Blackhole Cards

1. Open a Terminal window and run:

```bash
tt device status
```

2. You should see four rows, one for each Blackhole chip in your TT-QuietBox 2:

```
                Tenstorrent devices (driver: TT-KMD 2.11.0)
┏━━━┳━━━━━━━┳━━━━━━━━━━━━━━┳━━━━━━━━━┳━━━━━━━━┳━━━━━━━━━━━┳━━━━━━━━━┳━━━━━━┓
┃ # ┃ Board ┃ Bus ID       ┃ Temp    ┃ Power  ┃ AIClk     ┃ Voltage ┃ DRAM ┃
┡━━━╇━━━━━━━╇━━━━━━━━━━━━━━╇━━━━━━━━━╇━━━━━━━━╇━━━━━━━━━━━╇━━━━━━━━━╇━━━━━━┩
│ 0 │ p300c │ 0000:01:00.0 │ 43.9 °C │ 31.0 W │ 800.0 MHz │ 0.71 V  │ True │
│ 1 │ p300c │ 0000:02:00.0 │ 44.4 °C │ 17.0 W │ 800.0 MHz │ 0.71 V  │ True │
│ 2 │ p300c │ 0000:03:00.0 │ 43.6 °C │ 16.0 W │ 800.0 MHz │ 0.72 V  │ True │
│ 3 │ p300c │ 0000:04:00.0 │ 45.1 °C │ 16.0 W │ 800.0 MHz │ 0.72 V  │ True │
└───┴───────┴──────────────┴─────────┴────────┴───────────┴─────────┴──────┘
```

3. For a live, interactive view, run `tt smi`. This opens TT-SMI, Tenstorrent's command line utility that displays devices, device telemetry and other system information. Press Q on your keyboard to close it.

```{figure} ./screencap-tt-smi-qb2.jpg
:width: 80%
```

:::{admonition} Important
:class: caution
If you don’t see all four accelerators listed, please [visit the troubleshooting page.](./support-bh-2.md)
:::

:::{note}
Setting up your TT-QuietBox 2 for more than one person? {ref}`Follow these steps to set up another user on your TT-QuietBox 2 <qb2-add-new-user>`.
:::

---

## Step 8: Log In to Hugging Face

Tenstorrent software downloads open-source AI model weights from [Hugging Face](https://huggingface.co), a free, open source community for collaborating on AI models and applications. A Hugging Face access token is the security key that allows model weights to be downloaded to your machine. Read more about how user access tokens work in the [Hugging Face documentation](https://huggingface.co/docs/hub/en/security-tokens#how-to-manage-user-access-tokens).

To see the models supported on your TT-QuietBox 2, run `tt model list` in a Terminal window.

:::{note}
For [Qwen3-32B](https://huggingface.co/Qwen/Qwen3-32B), the model weights come pre-downloaded onto your TT-QuietBox 2, and you can serve it in Step 9 without logging in. Most other models download their weights from the Hub, and the login is needed even for models that have no license gate.
:::

1. Open a new browser window and navigate to [huggingface.co](https://huggingface.co).
2. Create or log in to your Hugging Face account.
3. Create your access token at [huggingface.co/settings/tokens](https://huggingface.co/settings/tokens) and copy it. It is only displayed once.
4. Some models ([Llama-3.1-8B-Instruct](https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct) and [Llama-3.3-70B-Instruct](https://huggingface.co/meta-llama/Llama-3.3-70B-Instruct), for example) require access to be granted by the model developer via the Hugging Face website. For these models, click **Request Access** and read and sign any required community license agreements.
5. In a Terminal window, run the command below. When it asks how you would like to log in, use the arrow keys to select **Paste an access token** and press Enter, then paste your token and press Enter again. The token is not displayed as you paste it. When the login succeeds, `tt` prints `Logged in as` followed by your Hugging Face username.

```bash
tt model login
```

## Step 9: Serve Your First Model with TT-Studio

[TT-Studio](https://github.com/tenstorrent/tt-studio) is Tenstorrent's simple web interface for running AI models.

1. In a Terminal window, start TT-Studio with Qwen3-32B:

```bash
tt serve Qwen3-32B --studio
```

2. The first time you run it, `tt` fetches the latest TT-Studio release, and TT-Studio asks you to accept its terms and offers a `tt-studio` shell shortcut. Setup may take a few minutes.
3. When the model is ready, `tt` prints a **Web UI** address. Open it in your web browser to reach the [Models Deployed page](http://localhost:3000/models-deployed).
4. On the **Models Deployed** page, click "Chat" or "API" to interact with the model in realtime.

:::{note}
Qwen3-32B comes pre-loaded on your TT-QuietBox 2. Downloading other models can take anywhere from a few minutes to a few hours, depending on the size of the model you’ve selected and the speed of your internet connection.
:::

## What to do Next

```{raw} html
<style>
.qb2-next { max-width: 100%; margin: 8px 0 4px; }

/* hero banner */
.qb2-next-hero {
  background: linear-gradient(120deg, #6454a0 0%, #8a6fd6 58%, #b58ad6 100%);
  border-radius: 12px;
  padding: 24px 28px;
  color: #fff;
  margin-bottom: 22px;
  box-shadow: 0 8px 24px rgba(100, 84, 160, 0.28);
}
.qb2-next-hero h3 { color: #fff !important; margin: 0 0 8px; font-size: 1.4rem; font-weight: 700; display: block; overflow-x: visible; }
.qb2-next-hero p  { color: rgba(255,255,255,0.93); margin: 0 0 16px; font-size: 0.98rem; line-height: 1.55; }
.qb2-next-btn {
  display: inline-block; background: #fff; color: #6454a0 !important;
  font-weight: 700; padding: 7px 16px; font-size: 0.9rem; border-radius: 8px;
  text-decoration: none !important; transition: transform .15s ease, box-shadow .15s ease;
}
.qb2-next-btn:hover { transform: translateY(-2px); box-shadow: 0 6px 16px rgba(0,0,0,0.22); }
</style>

<div class="qb2-next">

  <div class="qb2-next-hero">
    <h3>&#128640; Your TT-QuietBox 2 is Ready. Now the Fun Begins.</h3>
    <p>Four Blackhole&trade; chips, 480 Tensix cores, and 128&nbsp;GB of memory are sitting on your desk, with no token quotas or rate limits. We've packed in a boatload of content to put it to work. Start with the welcome guide for hands-on, interactive lessons across the whole Tenstorrent ecosystem.</p>
    <a class="qb2-next-btn" href="welcome.html">Open the welcome guide &rarr;</a>
  </div>

</div>
```

---

## Need Additional Support?

If you encounter any issues, or have a question that isn't covered in this guide, please [raise a support request.](https://tenstorrent.atlassian.net/servicedesk/customer/portal/1) Our team will review your request and provide assistance.

