# 🔐 Raspberry Pi Pico RFID Access Control System

A complete RFID access control project for the Raspberry Pi Pico using the MFRC522 reader, an SSD1306 OLED display, a servo motor for the door lock, and an RGB LED with buzzer for user feedback.
<img width="912" height="1157" alt="rfidCover" src="https://github.com/user-attachments/assets/1a911023-81b6-489f-af85-50c691980664" />


## ✨ Features

- **RFID Authentication**: Reads MIFARE Classic 1K tags.
- **OLED Display**: Shows system status, lock state, and user greetings.
- **Servo Lock**: Physically simulates a door locking/unlocking mechanism.
- **Feedback System**: RGB LED indicators and PWM-based buzzer tones (Success/Error melodies).
- **Access Logging**: Saves all granted and denied attempts to an `access.log` file on the Pico.
- **Admin Mode**: Add new cards dynamically at runtime by scanning a Master Card (no code changes needed!).
- **Power Management**: OLED and LEDs turn off automatically after 10 seconds of inactivity to save power.
- **Anti-Spam**: Cooldown mechanism prevents rapid repeated scanning of the same card.
- **Fault Tolerant**: Handles OLED I2C disconnections or RFID SPI glitches gracefully.

## 🧰 Hardware Requirements

1. Raspberry Pi Pico (or Pico W)
2. MFRC522 RFID Module
3. SSD1306 OLED Display (I2C, 128x64)
4. SG90 Micro Servo
5. Active or Passive Buzzer
6. Common Cathode RGB LED (or 3 separate LEDs)
7. 3x 220Ω - 330Ω Resistors (for LEDs to protect GPIO pins)
8. Jumper wires & Breadboard

## 🔌 Wiring Schematic & Pinout

| Component | Pin Name | Pico GPIO | Physical Pin | Notes |
|-----------|----------|-----------|--------------|-------|
| **RGB LED** | Red | GP0 | 1 | Use 330Ω resistor |
| | Green | GP1 | 2 | Use 330Ω resistor |
| | Blue | GP2 | 4 | Use 330Ω resistor |
| | GND | GND | 3 | |
| **MFRC522** | MISO | GP4 | 6 | SPI0 RX |
| | CS (SDA) | GP5 | 7 | SPI0 CSn |
| | SCK | GP6 | 9 | SPI0 SCK |
| | MOSI | GP7 | 10 | SPI0 TX |
| | RST | GP22 | 29 | |
| | 3.3V | 3V3 | 36 | **Strictly 3.3V!** |
| | GND | GND | 38 | |
| **OLED** | SDA | GP8 | 11 | I2C0 SDA |
| | SCL | GP9 | 12 | I2C0 SCL |
| | VCC | 3V3 | 36 | |
| | GND | GND | 38 | |
| **Buzzer** | Signal | GP15 | 20 | |
| | GND | GND | 23 | |
| **Servo** | PWM | GP16 | 21 | |
| | VCC | VBUS (5V) | 40 | Servos typically need 5V |
| | GND | GND | 38 | |

> **⚠️ Hardware Safety Note:** Always use current-limiting resistors (e.g., 330Ω) between the Pico's GPIO pins and the RGB LED pins. Drawing too much current can permanently damage the Pico. The MFRC522 operates strictly on 3.3V logic; do not connect its VCC to 5V.

## 🚀 Setup & Installation

1. **Install MicroPython**: Flash your Raspberry Pi Pico with the latest MicroPython UF2 firmware.
2. **VS Code Setup**: We recommend using VS Code with the **MicroPico** extension.
3. **Upload Files**: Upload all `.py` files to your Pico's root directory:
   - `main.py`, `config.py`, `access_log.py`, `user_manager.py`
   - `mfrc522.py`, `ssd1306.py`
4. **Run**: Restart the Pico or run `main.py`.

## 📂 Project Structure

- `main.py` - Core execution loop, state management, UI updates, and power management.
- `config.py` - Pin definitions, system parameters, and default users.
- `user_manager.py` - Manages persistent users via `users.json`.
- `access_log.py` - Module to read/write the `access.log` file on the Pico.
- `test_simulation.py` - Unit tests for the authentication logic.

## 🛠️ Operating Instructions

- **Normal Use**: Scan a registered card to unlock the door. The system goes to sleep after 10s of inactivity.
- **Adding a new user (Admin Mode)**: 
  1. Scan the designated Master Card (defined in `config.py` as `ADMIN_CARD_UID`).
  2. The OLED will say "ADMIN MODE" and the LED will turn purple.
  3. You have 10 seconds to scan a brand new card. It will automatically be registered and saved to `users.json`.
- **Servo angles**: Change `SERVO_LOCKED_ANGLE` and `SERVO_UNLOCKED_ANGLE` in `config.py` if your physical door mount requires different rotation.
