# config.py
"""
Configuration settings for the RFID Access Control System.
Contains pin assignments, system settings, and default users.
"""

# Default key for MIFARE Classic 1K authentication
DEFAULT_KEY = [0xFF] * 6
BLOCK_ADDR = 1

# Hardware Pins
RED_LED_PIN   = 0
GREEN_LED_PIN = 1
BLUE_LED_PIN  = 2

RFID_MISO = 4
RFID_CS   = 5
RFID_SCK  = 6
RFID_MOSI = 7
RFID_RST  = 22

OLED_SDA  = 8
OLED_SCL  = 9
OLED_ADDR = 0x3C

BUZZER_PIN = 15
SERVO_PIN  = 16

# System Settings
SERVO_LOCKED_ANGLE = 0
SERVO_UNLOCKED_ANGLE = 90
DOOR_OPEN_TIME_SEC = 3
COOLDOWN_TIME_MS = 3000  # Anti-spam cooldown per UID
I2C_FREQ = 400000

# Power Management
OLED_TIMEOUT_MS = 10000  # Turn off OLED after 10 seconds of inactivity

# Master / Admin Card for registering new cards
ADMIN_CARD_UID = [45, 251, 17, 7]  # Set this to your Master Card's UID

# Default Authorized Users Database (Fallback if users.json is missing)
AUTHORIZED_USERS = [
    {"uid": [45, 251, 17, 7],  "name": "Srun Sochettra"},
    {"uid": [92, 229, 246, 5], "name": "Sochettra_C2"},
]
