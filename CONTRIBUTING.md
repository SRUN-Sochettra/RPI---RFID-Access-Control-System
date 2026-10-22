# Contributing

Keep changes focused on the MicroPython prototype. Preserve the distinction between UID lookup, card-block reading and display names.

## Verification

The existing desktop tests target a removed API. Replace their expectations with focused tests for user_manager using isolated temporary files and synthetic UIDs. Cover missing/corrupt JSON, duplicates, failed saves and unauthorised cards. Do not claim hardware coverage from mocks or CPython syntax checks.

Hardware changes need a separate bench review of grounding, power, protection, actuator limits and the actual module specifications. Test on a non-security-critical demonstration rig, not an occupied doorway. Report firmware, wiring/configuration, observed outcomes and untested failure paths.

Useful board scenarios include enrolment persistence after restart, storage failure, absent OLED/reader, repeated scans, admin timeout and interruption while unlocked. Avoid real personal names and access credentials in public reports.

## Pull requests

Explain the problem, smallest change, tests actually run, hardware impact and recovery approach. Keep unrelated refactors and private users/log files out of commits. Follow [SECURITY.md](SECURITY.md) for sensitive reports.
