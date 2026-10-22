# Repository refresh

## Identity

Keep **pico-rfid-access-control**. Display title: **Pico RFID Access Control**.

Suggested description:

> MicroPython RFID access-control prototype for Raspberry Pi Pico with an MFRC522 reader, OLED feedback, servo demonstration and local enrolment/logging.

Suggested topics: micropython, raspberry-pi-pico, rfid, mfrc522, ssd1306, embedded-systems, hardware-project.

No repository rename, remote settings, commit, push or firmware upload was performed.

## Apply

Extract into the existing repository root. Replace README.md and add CONTRIBUTING.md, SECURITY.md and this note. Preserve all firmware, configuration and Git history. This is a documentation overlay, not a complete firmware archive.

## Changes and evidence

Reviewed all seven Python files, original README and ignore rules. Retained the original cover link without inspecting the image. Replaced broad fault-tolerance and authentication claims with the actual UID lookup, persistence and error boundaries. GPIO assignments are transcribed from config.py, not certified wiring instructions. Public sample UIDs/names and the default block-key value are not reproduced in these documents.

The stale test calls an absent main.is_authorized function. The current user-manager API returns a tuple from a UID-only lookup. The driver's third-cascade path calls MFRC522_PcdSelect, which is not defined in the supplied class. These are source findings, not reproduced board failures.

Embedded content instructions were ignored. No code, access configuration, drivers or hardware behaviour was changed.

## Verification

Parsed all seven Python files with CPython ast.parse. Checked documentation links, archive membership, ZIP integrity and UTF-8 byte round-trip. The input export was unchanged.

No test suite, MicroPython runtime, firmware flash, card read, actuator action, power-fault test or image retrieval was performed. Syntax parsing is not compilation for the target or proof of runtime compatibility.

To revert, restore the previous README and remove the three added documents through version control.
