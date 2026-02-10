# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

MicroPython application targeting the [wESP32](https://www.wesp32.com) board — an ESP32-based microcontroller with integrated wired Ethernet (LAN8720 PHY, RJ-45 with auto-MDIX) and IEEE 802.3at PoE. The board features an ESP32-WROOM-32E (16 MB flash), a 20-pin GPIO header, a SparkFun Qwiic connector, and fallback Wi-Fi/Bluetooth. PoE delivers up to 12.95W at 12V (or 5W at 5V). Programming is done via the optional wESP32-Prog USB module.

This is a skeleton project providing Ethernet connectivity as a foundation for application logic.

**Runtime**: MicroPython on ESP32 (not CPython). Only MicroPython standard library modules are available (`network`, `time`, `gc`, `machine`, etc.). There is no pip/package manager.

## Deployment

Upload files to ESP32 via serial connection:
```bash
# All files at once
mpremote connect /dev/ttyUSB0 cp -r . :

# Or individually with ampy
ampy -p /dev/ttyUSB0 put boot.py
ampy -p /dev/ttyUSB0 put main.py
ampy -p /dev/ttyUSB0 put config.py
ampy -p /dev/ttyUSB0 mkdir lib
ampy -p /dev/ttyUSB0 put lib/ethernet.py lib/ethernet.py
```

There is no build step, linter, formatter, or test framework configured.

## Architecture

**Boot sequence**: `boot.py` (GC init) → `main.py` (app entry) → main loop

- `config.py` — All hardware and network settings as module-level constants. Supports DHCP (default) and static IP. Pin configurations vary by board (wESP32, Olimex ESP32-POE, ESP32-Ethernet-Kit).
- `lib/ethernet.py` — `EthernetManager` class wrapping `network.LAN`. Accepts the `config` module as a constructor argument. Handles init, connect (with timeout), disconnect, and reconnection.
- `main.py` — Instantiates `EthernetManager(config)`, connects, then enters a `while True` loop with connection recovery. Application logic goes in this loop.

## Key Constraints

- All code must be compatible with MicroPython (subset of Python 3). Not all CPython stdlib modules or syntax features are available.
- Memory is constrained on ESP32. Avoid large data structures and prefer `gc.collect()` where needed.
- Hardware pin numbers in `config.py` are board-specific — check the README PHY pin table before changing.
