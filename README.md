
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
  - <strong>Faster Homing &amp; Accurate Leveling:</strong> Increased homing motor speeds to be faster while staying safe, plus a 7&times;7 bed leveling grid for accurate meshes on flexible build plates.<br>
  - <strong>Accurate PID Tuning:</strong> PID Autotuning runs 8 cycles for tighter thermal stability—especially helpful on modded printers where stock values are inaccurate.<br>
  - <strong>Sprite SE Extruder Ready:</strong> Download the <code>Sprite-SE-Extruder</code> release for plug-and-play Sprite SE support (424.9 E-steps and reduced 550 mA motor current for cooler operation).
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
