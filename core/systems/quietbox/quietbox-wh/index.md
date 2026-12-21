---
myst:
  html_meta:
    product-name: TT-QuietBox Wormhole™, Wormhole™ Networked AI Processor, Tensix core
    technology-concepts: PCIe, QSFP-DD, Installation, Setup, Specifications, Electrostatic Discharge (ESD), Basic Input/Output System (BIOS)
    document-type: Product Guide
---

# TT-QuietBox (Wormhole)

This page covers everything for the TT-QuietBox Wormhole workstation: how to
receive and set it up, and its full hardware specifications. Use the page
navigation on the right to jump between sections.

## Receiving, Unboxing, and Setup

This guide provides system administrators, hardware engineers, and users responsible for the initial setup of Tenstorrent hardware with step-by-step instructions. You will learn to safely unbox a TT-QuietBox Wormhole™ workstation, connect all required hardware components, and install the recommended operating system.

### **Before You Begin**

Before you begin, choose a clear, stable, and spacious area for the TT-QuietBox Wormhole™ workstation. The system ships in a palletized wooden crate. Ensure you have at least two people and enough room for them to maneuver comfortably and safely around the crate and system. Clear the area where you intend to use the TT-QuietBox Wormhole™ and ensure to use a dedicated circuit and outlet, as specified in the [electrical safety warning](#safety-warnings) linked below. Also, confirm that all vents are clear of obstructions or other objects.

:::{warning}
The fully palletized and crated shipment weighs approximately 134 lbs (61 kg), and the workstation itself weighs approximately 80 lbs (36 kg). Unboxing and lifting require at least two people for safe maneuverability.

Do not proceed with unboxing or installation if you suspect shipping damage to the system. Contact Tenstorrent support by [raising a support request.](https://tenstorrent.atlassian.net/servicedesk/customer/portal/1) Our team will review your request and provide assistance.
:::

### **Required Tools**

For unboxing, you will need the following tools:

* Phillips head screwdriver  
* Scissors or a similar cutting tool

For setup, you will need the following:
* Keyboard
* Mouse
* Monitor

---

### **Step 1: Unboxing the Workstation**

Follow these steps to unbox your TT-QuietBox Wormhole™ workstation:

1. **Position the crate.** Position the crate in your prepared unboxing area, ensuring ample space for two people to work around it.  

![](qb_setup_1.jpg)

2. **Remove plastic wrap.** Remove the outer plastic wrap and cut the two lifting straps looped around the crate.  


![](qb_setup_2.jpg)

3. **Open the crate.** Use a **Phillips head screwdriver** to remove the six screws from the top panel of the crate. Lift off the top panel.  

![](qb_setup_3.jpg)

4. **Remove the system from the crate.** Remove the protective styrofoam from inside the crate. Use the two lifting straps to vertically lift the inner cardboard box out of the wooden crate. Do not tilt the box sideways during this process.  

![](qb_setup_4.jpg)

5. **Open the cardboard box.** Cut the two lifting straps off the cardboard box and open the top flaps.  

![](qb_setup_5.jpg)

6. **Unpack accessories.** Remove the documentation and the accessory bag from the box and set them aside.  

![](qb_setup_6.jpg)

7. **Remove the workstation from the cardboard box.** Reach into the short sides of the box, secure your hands under the supportive styrofoam, and lift the TT-QuietBox Wormhole™ workstation out of the box. Place it in your workspace.  

![](qb_setup_7.jpg)

8. **Remove additional packing material.** Remove any remaining packaging from the exterior of the TT-QuietBox Wormhole™ workstation.  

<div style="display: flex;">

:::{figure} qb_setup_8.jpg
:figclass: no-space
:::

:::{figure} qb_setup_9.jpg
:figclass: no-space
:::

</div>

9. **Inspect the system.** Inspect the workstation to ensure all components are properly mounted and secured. The system ships with sufficient liquid coolant for long-term operation; adding or purchasing coolant is not necessary.

---

### **Step 2: Setting Up the Hardware**

Follow these steps to set up the hardware for your TT-QuietBox Wormhole™ workstation:

1. **Connect the power cable.** Connect the provided C19 power cable to the workstation and then to a dedicated power outlet.  

![](qb_setup_power.jpg)

2. **Connect QSFP-DD cables.** The included Quad Small Form-factor Pluggable Double Density (QSFP-DD) cables and internal Warp 100 bridges enable high-speed interconnectivity between the Tenstorrent Tensix cores. Your system includes four Wormhole™ n300 Accelerators, internal Warp 100 bridges and two external QSFP-DD cables to create the processor mesh. 

![](https://docs.tenstorrent.com/_images/wh_portspec.png)

The TT-QuietBox ships with the Warp 100 bridges connected, but the two QSFP-DD cables will need to be connected. Connect them according to the system topology diagram below. Ensure each cable is aligned correctly and clicks into place; do not force the connections.

![](qb_topology.png)

One QSFP-DD cable will need to be connected to **Port 1** on the cards in **Slots 1 and 4**.

One QSFP-DD cable will need to be connected to **Port 2** on the cards in **Slots 3 and 2**.


3. **Connect to the network.** For host system network access, connect a standard Ethernet cable (Cat 6 or better, user-provided) to an RJ45 LAN port on the rear panel. The **LAN1** and **LAN2** ports are 10GbE, while **LAN3** and **LAN4**are 1GbE.

:::{note}
The port that is not outlined in the following image is the BMC management port.
:::

![](qb_lan.png)

4. **Connect peripherals.** Connect your monitor, keyboard, and mouse (user-provided). A VGA-to-HDMI adapter is included for monitors that require an HDMI connection. **Be sure to plug in both the VGA and USB-A connectors to the rear panel for a video signal to be transmitted.**
5. **Power on the system.** Locate the main power supply switch on the rear of the workstation and set it to the **ON** position. Press the system power button on the front panel.

:::{note}
The system's initial hardware initialization during its first Power-On-Self-Test (POST) may require up to 10 minutes before displaying the BIOS screen. If after 10 minutes you do not see the BIOS screen, please [raise a support request.](https://tenstorrent.atlassian.net/servicedesk/customer/portal/1)
:::

---

### **Step 3. Install Operating System**
The TT-QuietBox system ships without an operating system installed. Tenstorrent recommends preparing a bootable USB flash drive with an installer for Ubuntu 22.04 LTS (Jammy Jellyfish) to ensure proper performance and compatibility with the Tenstorrent software stack. 

:::{note}
TT-QuietBox uses an ASRock Rack SIENAD8-2L2T motherboard; the manual for that motherboard is available [here](https://www.asrockrack.com/general/productdetail.asp?Model=SIENAD8-2L2T#Manual).
:::

To install Ubuntu 22.04 LTS (Jammy Jellyfish) from a USB flash drive, first plug in the drive to an available USB Type-A port.

You can either enter the system's BIOS/UEFI setup to adjust the boot order or enter a boot menu during Power-On-Self-Test (POST):

#### Option 1: Adjust Boot Order

- Power on or restart the system
- Press the `F2` or `Delete` key during Power-On-Self-Test (POST) to enter UEFI
- Navigate to the `Boot` section
- Set your USB flash drive as the primary boot device
- Select `Save Changes and Exit`; the system will restart and should now boot from your USB flash drive
- Follow the on-screen Ubuntu installation prompts

#### Option 2: Use Boot Menu

- Power on or restart the system
- Press the `F11` key during Power-On-Self-Test (POST)
- Select your USB flash drive
- Follow the on-screen Ubuntu installation prompts

#### **Securing the Base Management Controller (BMC)**

This step is required. Log in to the Base Management Controller (BMC) included with the system and change its password before you put the system into use. The BMC runs independently of the host operating system, so you can reach it from any computer on the management network, including while the workstation is powered off or has no operating system installed. To log in to the BMC and change its password, complete these steps:

1.  Connect an additional Ethernet cable to the BMC management port on the rear panel of your system, shown in **Step 2: Setting Up the Hardware** above.
2.  Find the address the BMC obtained over DHCP, using either method:
    *   **From the host operating system**, run `sudo ipmitool lan print 1` and note the **IP Address** field. If the command is unavailable, install it with `sudo apt install ipmitool`.
    *   **From the BIOS**, restart the system, press the `F2` or `Delete` key during Power-On-Self-Test (POST), and go to **Server Management** → **BMC Network Configuration**. The address is listed as **Station IP Address**.
3.  From a computer on the same network as the BMC management port, open a web browser and go to `https://<bmc-ip-address>`, replacing the placeholder with the address from the previous step.
4.  When prompted, log in with the BMC username and password that Tenstorrent emailed to you when your system shipped. If you cannot find that email, [raise a support request](https://tenstorrent.atlassian.net/servicedesk/customer/portal/1).
5.  Change the BMC password. In the BMC web interface, go to **Settings** → **User Management**, select the user you logged in as, enter a new password in the **Password** and **Confirm Password** fields, and save the change. Use a strong password that you do not use anywhere else.

:::{warning}
Changing the BMC password is required. The BMC gives full remote control of the system, including power, console, and firmware, to anyone who can reach its network port and log in. Do not leave the factory-set password in place, and keep the BMC management port on a trusted network.
:::

:::{note}
TT-QuietBox has its own BMC credentials. Do not use the manufacturer default credentials listed in the ASRock Rack SIENAD8-2L2T motherboard manual.
:::

### **Step 4: Verifying System Recognition of Wormhole n300 Accelerators**

Once logged into the system, execute these commands in a terminal to download the latest list of PCI device IDs and list the recognized devices:
```bash
sudo update-pciids
lspci -d 1e52:
```

You should see an output which lists four recognized accelerators:
```
31:00.0 Processing accelerators: Tenstorrent Inc Wormhole
4b:00.0 Processing accelerators: Tenstorrent Inc Wormhole
b1:00.0 Processing accelerators: Tenstorrent Inc Wormhole
ca:00.0 Processing accelerators: Tenstorrent Inc Wormhole
```

:::{admonition} Important
:class: danger
If you don’t see all four accelerators listed, please [raise a support request.](https://tenstorrent.atlassian.net/servicedesk/customer/portal/1) Our team will review your request and provide assistance.
:::

---

### **Step 5: Installing the Tenstorrent Software Stack**

The Tenstorrent CLI, `tt`, installs and updates the Tenstorrent software, operates your hardware, and serves models. The steps below are the short path to a running model. For details, see [Installing Tenstorrent Software](../../../getting-started/README.md) and [Serve Models](../../../getting-started/serve-models.md).

1. Install `tt` by following [Install the Tenstorrent CLI Dependencies](../../../getting-started/README.md#install-the-tenstorrent-cli-dependencies) and [Step 1: Install the Tenstorrent CLI](../../../getting-started/README.md#step-1-install-the-tenstorrent-cli), then confirm it runs:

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

4. After the reboot, confirm that `tt` lists eight rows, an `n300 L` and an `n300 R` row for each Wormhole n300 accelerator:

    ```bash
    tt device status
    ```

5. Confirm the accelerators form a mesh. If the command does not report `Mesh`, follow [Step 4 of Installing Tenstorrent Software](../../../getting-started/README.md#step-4-wormhole-only-configure-the-mesh-topology):

    ```bash
    tt-topology -ls
    ```

6. Log in to Hugging Face with an [access token](https://huggingface.co/settings/tokens). Most models download their weights from the Hub, and the login is needed even for models that have no license gate:

    ```bash
    tt model login
    ```

7. See the models supported on your TT-QuietBox, then serve one with TT-Studio, replacing `<model>` with a name from the list:

    ```bash
    tt model list
    tt serve <model> --studio
    ```

    The first time you run it, `tt` fetches the latest TT-Studio release, and TT-Studio asks you to accept its terms and offers a `tt-studio` shell shortcut. When the model is ready, `tt` prints a **Web UI** address. Open it in your web browser to use the model.

    On a Wormhole system, a model can be listed and still be refused by `tt serve`. To check a model before you download anything, see [Choose a Model](../../../getting-started/serve-models.md#step-1-choose-a-model).

---

### **Need Additional Support?**

If you encounter any issues, or have a question that isn't covered in the documentation, please [raise a support request.](https://tenstorrent.atlassian.net/servicedesk/customer/portal/1) Our team will review your request and provide assistance.

## Specifications and Requirements

This document provides system administrators and engineers with detailed technical specifications for the TT-QuietBox® Wormhole™ (TW-04001) workstation. It lists package contents, hardware components, physical dimensions, and operating requirements.

### **Package Contents**

The Tenstorrent TT-QuietBox Wormhole (TW-04001) system package includes the following items:

* Tenstorrent TT-QuietBox Wormhole System  
* C19 Power Cable, 1.8m/6ft.  
* 2x QSFP-DD 400GbE Cable, 0.6m/2ft.  
* VGA-to-HDMI Adapter

:::{warning}
The TT-QuietBox is shipped in a wooden crate with a total weight of approximately 134 lbs (61 kg). The system itself weighs approximately 80 lbs (36 kg). At least two people are required to move and uncrate the system safely.
:::

For assembly instructions, refer to the [Unboxing and Setting Up the TT-QuietBox Workstation Guide](#receiving-unboxing-and-setup). If you encounter issues, refer to the [Troubleshooting Common Hardware Issues page](../common/support.md).

### **System Specifications**

| Specification | Details |
| ----- | ----- |
| CPU | [AMD EPYC™ 8124P](https://www.amd.com/en/products/cpu/amd-epyc-8124p) (16 Cores / 32 Threads, up to 3.0 GHz) |
| Motherboard | ASRock Rack [SIENAD8-2L2T](https://www.asrockrack.com/general/productdetail.asp?Model=SIENAD8-2L2T#Specifications)* |
| Memory | 512 GB (8x64 GB) DDR5-4800 ECC RDIMM (0 Slots Free) |
| Storage | 4 TB NVMe PCIe 4.0 x4 |
| Tenstorrent Processors | 4x Tenstorrent Wormhole™ n300 Tensix Processor |
| Included Cables | 4x [Warp 100 Bridge](../../../aibs/warp100.md)<br />2x QSFP-DD 400GbE Cable |
| Host Connectivity | 2x RJ45 10GBase-T via Intel® X710<br />2x RJ45 1GBase-T via Intel® I210<br />4x USB 3.1 Gen 1 (5 Gbps) Type-A (2x Front, 2x Rear)<br />1x VGA<br />1x IPMI | 2x RJ45 10GBase-T via Intel® X710<br />2x RJ45 1GBase-T via Intel® I210<br />4x USB 3.1 Gen 1 (5 Gbps) Type-A (2x Front, 2x Rear)<br />1x VGA<br />1x IPMI |
| Tensix Processor Connectivity | 8x QSFP-DD Active 200G (2 per card) |
| Power Supply | 1650W 80 PLUS Platinum |
| Operating System | None |
| System Dimensions | 10" x 21.5" x 20" (W x D x H) / 254mm x 546mm x 508mm |
| System Weight | 79.7 lbs / 36.2 kg |
| Shipped Dimensions | 18" x 33" x 27" (W x D x H) / 453mm x 839mm x 686mm |
| Shipped Weight | 132.7 lbs / 60.2 kg |

**Early prototypes of this system employed the TYAN Tomcat HX S8040 motherboard ([S8040GM4NE-2T](https://www.tyan.com/Motherboards_S8040_S8040GM4NE-2T)).*

### **Environment**
The TT-QuietBox system ships without an operating system installed. We recommend installing Ubuntu 22.04 (Jammy Jellyfish) to properly install the Tenstorrent Software Stack.

The TT-QuietBox Liquid-Cooled Desktop Workstation is designed to operate at up to 35°C/95°F external ambient temperatures.

### **Safety Warnings**

#### **Electrical Safety**

:::{danger}
Failure to follow these electrical safety instructions may result in electric shock, fire, or damage to the equipment.
:::

* Connect the system to a dedicated AC power circuit with sufficient capacity to support the full power draw of the TT-QuietBox Blackhole® workstation, including peak loads under heavy AI model execution.  
* Do not share the outlet with other high-power devices. Avoid using household surge strips, extension cords, or multi-outlet power taps; not all are rated for the sustained current of this system.  
* Use only the provided C19 power cable, and ensure it is plugged into a properly grounded outlet. Do not bypass or disable the grounding pin.  
* Verify that the circuit wiring and breaker rating meet or exceed the combined system requirements, including liquid-cooling support and all accelerator cards.  
* If the circuit becomes overloaded or if the breaker trips during power-up or operation, immediately disconnect and remove power. Then, have a qualified electrician inspect and verify the circuit’s capacity before resuming setup.  
* Never attempt to reset or bypass a tripped breaker without first confirming the circuit integrity; failure to do so may result in overheating, voltage drop, or irreversible damage.

#### **Electrostatic Discharge Safety**

:::{admonition} Important
:class: warning
Before opening the TT-QuietBox Blackhole® workstation or handling any internal components, you must discharge static electricity from your body to avoid damaging sensitive hardware. Electrostatic discharge can permanently damage Tensix cores, memory modules, or other components. Handle with care and always follow ESD-safe practices.
* Touch a grounded metal surface, such as a grounded rack, chassis, or power supply casing, before and during internal handling.  
* Ideally, wear an ESD wrist strap connected to a verified ground point.  
* Avoid working on carpeted floors or in low-humidity environments where static buildup is more likely.  
* Do not touch any processor, memory module, connector, or printed circuit board (PCB) circuitry unless absolutely necessary, and only after properly discharging.
:::

## Related pages

* {doc}`Software Setup </getting-started/README>` — install the Tenstorrent software stack.
* {doc}`Troubleshooting <../common/support>` — common hardware issues and fixes.
