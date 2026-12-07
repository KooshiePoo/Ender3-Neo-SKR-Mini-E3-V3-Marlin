
<p align="center">
  <img src="docs/Kooshies-Logo.png" width="420" alt="Kooshies Logo" />
</p>

<h1 align="center">Ender 3 Neo — SKR Mini E3 V3.0 Marlin Firmware</h1>

<p align="center">
  <a href="/LICENSE"><img alt="GPL-3.0 License" src="https://img.shields.io/badge/License-GPLv3-blue.svg"></a>
  <img alt="Marlin Version" src="https://img.shields.io/badge/Marlin-2.1.x%20(bugfix)-0085ff">
</p>

<p align="center">
  Custom <strong>Marlin 2.1.x</strong> firmware for the <strong>Creality Ender 3 Neo</strong> upgraded with a <strong>BIGTREETECH SKR Mini E3 V3.0 (STM32G0B1RE)</strong> mainboard and <strong>CR Touch</strong> bed leveling.<br><br>
  <strong>Features:</strong><br>
  - <strong>Custom Graphics &amp; UI:</strong> New logos, better menus, and better organized menus.<br>
  - <strong>Faster Homing &amp; Accurate Leveling:</strong> Increased homing motor speeds to be faster while staying safe. Bed leveling has been increased to a 7x7 grid for more accurate meshes with flexible build plates.<br>
  - <strong>Accurate PID Tuning:</strong> PID Autotuning uses more cycles to get very accurate variables—especially good for modded printers where stock values are inaccurate.<br>
  - <strong>Sprite SE Extruder Ready:</strong> Download the <code>Sprite-SE-Release</code> for plug-and-play Sprite SE Extruder support, with decreased motor current for a cooler-running extruder motor.
</p>


<p align="center">
<strong>Ender 3 Neo:</strong><br>
  <a href="https://github.com/KooshiePoo/Ender3-Neo-SKR-Mini-E3-V3-Marlin/releases/download/latest/firmware.bin">
    <img src="https://img.shields.io/badge/Download%20firmware.bin-Latest%20Release-2ea44f?style=for-the-badge&logo=github&logoColor=white" alt="Download firmware.bin" />
  </a>
</p>
<p align="center">
<strong>Ender 3 Neo + Sprite SE Extruder:</strong><br>
  <a href="https://github.com/KooshiePoo/Ender3-Neo-SKR-Mini-E3-V3-Marlin/releases/download/Sprite-SE-Release/firmware.bin">
    <img src="https://img.shields.io/badge/Download%20firmware.bin-Latest%20Release-2ea44f?style=for-the-badge&logo=github&logoColor=white" alt="Download firmware.bin" />
  </a>
</p>





## 🛠️ Hardware Specifications

| Component | Configuration |
| :--- | :--- |
| **Printer Frame** | Creality Ender 3 Neo |
| **Mainboard** | BIGTREETECH SKR Mini E3 V3.0 (`BOARD_BTT_SKR_MINI_E3_V3_0` / `02010301`) |
| **MCU / Build Env** | STM32G0B1RET6 (`STM32G0B1RE_btt`) |
| **Bed Leveling Probe** | 5-Pin Creality CR Touch (`PC14` Z-Probe port with internal pull-up) |
| **Display** | Stock Ender 3 / CR-10 128×64 Monochrome Graphical LCD (`CR10_STOCKDISPLAY`) |
| **Stepper Drivers** | Onboard TMC2209 (UART mode — X, Y, Z, E0) |

---


## 🖥️ Screen Compatibility

Configured for **`CR10_STOCKDISPLAY`**, this compiled firmware works out of the box with:
* **Creality Ender 3 Neo** stock 128×64 monochrome LCD
* **Creality Ender 3 / Ender 3 Pro / CR-10** single-ribbon 128×64 monochrome LCDs
* **BIGTREETECH TFT35 E3 V3.0 / TFT24 / TFT50** in **Marlin Mode**

> **Using a BTT TFT35:** Connect the 10-pin ribbon cable from the SKR Mini E3 V3's **`EXP1`** port to the TFT's **`EXP3`** port. Press and hold the rotary encoder knob for **3 seconds** to switch from Touch Mode into **Marlin Mode** (to use Touch Mode, also connect the 5-pin TFT serial cable and ensure `SERIAL_PORT 1` / `SERIAL_PORT_2` are active in `Configuration.h`).

## 🔌 Wiring & Fan Pinout (SKR Mini E3 V3.0)

### 🌀 Cooling Fan Ports

| Board Port / Terminal | MCU Pin | Standard Builds (`main` / `Sprite-SE-Extruder`) | Dual Part-Fan Builds (`Dual-Part-Cooling-Fans` / `+ Sprite SE`) |
| :--- | :--- | :--- | :--- |
| **Constant 24V Terminals** | `24V / GND` |  | **Hotend Heatsink Fan** *(Always-on)* |
| **`FAN0`** | `PC6` | **Part Cooling Fan** (`M106`) | **Main Part Cooling Fan** (`M106 P0` / *Fan Speed*) |
| **`FAN1`** | `PC7` | **Hotend Heatsink Fan** *(Auto > 50°C)* | **Controller Enclosure Fan** *(Auto when active)* |
| **`FAN2`** | `PB15` | **Controller Enclosure Fan** *(Auto when active)* | **Secondary Part Cooling Fan** (`M106 P1` / *Fan Speed 2*) |

> **Dual Part Cooling Fan Script For Creality Slicer 4.8 (Synced Mode):** Made for creality slicer 4.8, It allows for 2 part cooling fans to be used in sequence, Set cooling fan to 50% in the slicer, and the first cooling fan will run at 100%, Set cooling fan to 100% in the slicer, and the second fan will run at 100% as well. For 50% fan speed on only 1 fan, set to 25% in slicer etc. To download
> **Search:** `M106 S(\d+)` → **Replace:** `M106 P0 S\1\nM106 P1 S\1`

> **Staged Dual-Fan Script (`0–50%` Fan 1 → `50–100%` Fan 2):** Want the first half of your slicer's fan slider (`0–50%`) to ramp **Main Fan (`P0`)** from `0–100%` and the second half (`50–100%`) to ramp **Secondary Fan (`P1`)** from `0–100%`?  
> 1. Download **[`StagedDualFans.py`](docs/StagedDualFans.py)** from the `docs/` folder of the **`Dual-Part-Cooling-Fans`** or **`Dual-Part-Cooling-Fans-Sprite-SE`** branch.  
> 2. Drop it into your slicer's post-processing scripts folder (e.g., `Creality Slicer 4.8.2\plugins\PostProcessingPlugin\scripts\` or `%APPDATA%\cura\<version>\scripts\`) and restart the slicer.  
> 3. Enable **Staged Dual Cooling Fans (0-50% P0, 50-100% P1)** under **Extensions → Post Processing → Modify G-Code**.

<img src="miniE3-v30-pinout.jpg" width="500" alt="Wiring Diagram" /> <img src="miniE3-v30-pinout dual.jpg" width="500" alt="Wiring Diagram" />

### 📍 Probe, Endstops & Display Connections
* **5-Pin CR Touch:** Plugged into the dedicated 5-pin **`Z-PROBE`** header (`PC14` signal with internal pull-up enabled; disconnect the stock Z-axis mechanical endstop switch).
* **X & Y Endstops:** Stock 2-pin switches plugged into **`X-STOP`** (`PC0`) and **`Y-STOP`** (`PC1`).
* **Stock Monochrome LCD (`CR10_STOCKDISPLAY`):** Single 10-pin ribbon cable connected to **`EXP1`** on the SKR Mini E3 V3.0.
* **Stepper Motors (`X`, `Y`, `Z`, `E0`):** Stock Creality motor cables plug directly into their matching board headers (no wire swapping required, including with the **Sprite Extruder SE** extension cable).

---

## 📐 Geometry & Probe Offsets

All travel bounds and probe coordinates follow Marlin's stock Ender 3 Neo physical endstop positions and CR Touch bracket geometry. Increased bed leveling grid size for use with flexible build plates: 

* **Printable Bed Size:** `235 × 235 mm` (`X_BED_SIZE 235`, `Y_BED_SIZE 235`)
* **Physical Endstop Offsets:** `X_MIN_POS -20`, `Y_MIN_POS -7`
* **Z-Homing:** Probe-assisted Z-homing (`USE_PROBE_FOR_Z_HOMING` + `Z_SAFE_HOMING`)
* **CR Touch Nozzle-to-Probe Offset:** `{ -39, -10, 0 }` *(adjust Z-offset via LCD Z-Offset Wizard)*
* **Auto Bed Leveling:** `7 × 7` Bilinear Grid (`AUTO_BED_LEVELING_BILINEAR`) with `15 mm` probe margin


---

## ✨ Enabled Firmware Features

* **Guided Calibration Tools:**
  * On-screen **Z-Offset Wizard** (`PROBE_OFFSET_WIZARD`)
  * **Assisted Bed Tramming** (`ASSISTED_TRAMMING`) for 4-corner spring leveling
  * On-screen **Hotend & Heated Bed PID Autotune** (`PID_AUTOTUNE_MENU`)
  * **Babystepping** (`BABYSTEPPING`) with live Z-offset linking
* **Custom LCD Interface:**
  * Alternate solid heated-bed & open-blade fan icons (`STATUS_ALT_BED_BITMAP`, `STATUS_ALT_FAN_BITMAP`)
  * Smooth 4-frame fan rotation (`STATUS_FAN_FRAMES 4`), active heater animations, and live heating percentages (`STATUS_HEAT_PERCENT`)
* **Reliability & Safety:**
  * Thermal runaway protection enabled for hotend and heated bed
  * EEPROM settings storage (`EEPROM_SETTINGS`)

---


## ⬇️ Download Instructions

Pre-compiled `firmware.bin` builds are generated automatically on every update:

1. Click the **Download Latest Firmware** badge at the top of this page (or open the **Actions** tab).


---

## 💾 Flashing & First-Time Setup

1. Format a microSD card as **FAT32** and copy **`firmware.bin`** onto the root directory (filename must be lowercase `firmware.bin`).
2. Power off the printer, insert the microSD card into the SKR Mini E3 V3 slot, and power on.
3. Wait ~15–20 seconds while the screen initializes. Once Marlin boots, verify on your PC that `firmware.bin` was renamed to **`FIRMWARE.CUR`**.
4. On the printer LCD, navigate to **Configuration → Restore Defaults**, then **Store Settings**.
5. Run your initial calibration sequence:
   * **PID Autotune:** *Configuration → Advanced Settings → Temperature → Autotune Nozzle / Autotune Bed* → **Store Settings**
   * **Bed Tramming:** *Level & CR Touch → Bed Tramming*
   * **Bed Leveling:** *Level & CR Touch → Level Bed*
   * **Z-Offset:** *Level & CR Touch → CR Touch Wizard* → **Store Settings**


---

## 📄 License

Based on [Marlin Firmware](https://marlinfw.org/) and distributed under the **GNU General Public License v3.0** — see the [LICENSE](/LICENSE) file for full details.
