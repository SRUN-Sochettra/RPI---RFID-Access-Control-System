# Pico RFID Access Control

**A MicroPython hardware prototype combining RFID scanning, a servo lock demonstration and local event logging.**

Built for Raspberry Pi Pico with an MFRC522 reader, a 128×64 SSD1306 I2C display, RGB indicators and a PWM buzzer. The application checks a local UID allowlist, displays access feedback and moves a servo for an authorised scan.

This is an educational prototype, not a certified physical-security system. Do not use it to secure occupied premises or safety-critical equipment. Source inspection is not proof of electrical, mechanical or access-control reliability.

![Original project cover](https://github.com/user-attachments/assets/1a911023-81b6-489f-af85-50c691980664)

The existing cover link is retained from the original README; its image and availability were not checked in this refresh.

## Features in the supplied source

- UID-based authorisation using a JSON user list, with configured defaults as fallback.
- Servo commands for locked/unlocked positions and a configured three-second open interval.
- OLED status, coloured indicators and distinct buzzer sequences.
- Master-card enrolment with a ten-second scan window.
- Granted/denied event records in `access.log`.
- OLED and indicator inactivity handling after ten seconds.
- Repeated-scan suppression based on the last UID and a three-second interval.

The inactivity feature does not put the whole microcontroller into deep sleep. The cooldown tracks the most recent UID, not an independent timer for every card. Master-card scans increment the in-memory scan count but are not written as granted/denied events.

## How access is decided

`user_manager.is_authorized(uid)` checks the UID only and returns an authorisation flag and stored name. A name read from card block 1 is used for display when available; it is not an additional authorisation factor. A failed block-authentication attempt can still return a UID for allowlist checking.

The master UID is handled before ordinary access checking and enters enrolment rather than the normal unlock path. Enrolment uses card text or a generated display name. There is no removal menu or separate enrolment confirmation.

## Hardware configuration

These are **GPIO numbers from config.py**, not a verified wiring diagram or physical header pin numbers:

| Function | Configured GPIO |
| --- | --- |
| Red / green / blue indicators | GP0 / GP1 / GP2 |
| MFRC522 MISO / CS / SCK / MOSI / RST | GP4 / GP5 / GP6 / GP7 / GP22 |
| OLED SDA / SCL | GP8 / GP9 |
| Buzzer signal | GP15 |
| Servo signal | GP16 |

The application configures I2C0 at 400 kHz, OLED address 0x3C, servo PWM at 50 Hz and locked/unlocked angles of 0°/90°. The reader driver defaults to SPI0. Confirm the actual modules, voltage/current requirements, grounding, protection and power arrangement against their manufacturer documentation before connecting anything. The previous direct servo-power suggestion is not retained as a validated design. No electrical or mechanical tests were performed here.

## Run on the board

The original setup uses MicroPython and VS Code with MicroPico. Use firmware compatible with your board; no firmware version is pinned or verified in this export.

Review `config.py` and replace the sample master/default-user entries with your own demo cards. The supplied values are public example configuration, not secrets. Upload these runtime modules to the board's filesystem root:

```text
main.py
config.py
access_log.py
user_manager.py
mfrc522.py
ssd1306.py
```

Restart the board or run main.py using your board tooling. Do not upload test_simulation.py as an application dependency. No pip requirements file or network service is used by these runtime modules. This refresh did not flash, upload or execute firmware.

## Files and persistence

| File | Role |
| --- | --- |
| [main.py](main.py) | Hardware initialisation, scan loop, enrolment and feedback |
| [config.py](config.py) | Pins, timing, servo angles and sample access configuration |
| [user_manager.py](user_manager.py) | UID lookup and JSON writes |
| [access_log.py](access_log.py) | Local event records and line-count-based scan total |
| [mfrc522.py](mfrc522.py) | Bundled RFID driver |
| [ssd1306.py](ssd1306.py) | Bundled OLED driver |

`users.json` is created on an enrolment write; missing or invalid JSON falls back to configured users. Writes replace the file directly, without an atomic-replacement or recovery mechanism. `add_user` currently reports success even when `save_users` returns false. The screen's success message therefore does not establish durable enrolment.

`access.log` stores UIDs and names in plain text. Timestamps use the board's local clock; no clock synchronisation is supplied. Logging failures are printed, not made a prerequisite for unlocking. No log rotation, storage limit or retention policy is implemented.

## Tests and known limits

The supplied test_simulation.py is stale: its three tests call main.is_authorized(uid, name), which is not defined. Current authorisation is in user_manager.py and does not validate a card name. Do not present these tests as passing coverage.

Additional source concerns include an undefined driver method on the third UID cascade path, incomplete RFID initialisation recovery and block-read paths that can return no card after successful authentication. The code attempts to lock on caught errors, but this does not establish fail-safe behaviour during power loss, actuator failure or startup faults.

All supplied Python files were parsed with CPython's AST parser during this refresh. That checks syntax only, not MicroPython compatibility, hardware operation or behavioural correctness. No unit tests, board execution or physical access scenarios were run.

See [CONTRIBUTING.md](CONTRIBUTING.md), [SECURITY.md](SECURITY.md) and [refresh notes](docs/repository-refresh.md).

## Licence

No licence file is included in the supplied export. This refresh assigns none and does not establish redistribution rights or provenance for the bundled drivers or cover image.
