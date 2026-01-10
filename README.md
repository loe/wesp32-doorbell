# ESP32 Ethernet MicroPython Project

MicroPython project for ESP32 with Ethernet connectivity (LAN8720 PHY).

## Project Structure

```
├── boot.py          # Runs first on boot
├── main.py          # Main application
├── config.py        # Configuration settings
└── lib/
    └── ethernet.py  # Ethernet connection manager
```

## Hardware

Tested with boards using LAN8720 Ethernet PHY:
- wESP32 (Silicognition)
- Olimex ESP32-POE
- ESP32-Ethernet-Kit

## Configuration

Edit `config.py` to match your hardware and network:

```python
# For DHCP (default)
STATIC_IP = None

# For static IP
STATIC_IP = "192.168.1.100"
GATEWAY = "192.168.1.1"
```

### PHY Pin Configuration

Default pins are for wESP32. Adjust for your board:

| Board | MDC | MDIO | PHY_ADDR | POWER |
|-------|-----|------|----------|-------|
| wESP32 | 23 | 18 | 0 | -1 |
| ESP32-POE | 23 | 18 | 0 | 12 |
| ESP32-Ethernet-Kit | 23 | 18 | 1 | -1 |

## Deployment

1. Install MicroPython on your ESP32:
   ```bash
   esptool.py --chip esp32 erase_flash
   esptool.py --chip esp32 write_flash -z 0x1000 esp32-idf4-*.bin
   ```

2. Upload files using mpremote or ampy:
   ```bash
   mpremote connect /dev/ttyUSB0 cp -r . :
   ```

   Or with ampy:
   ```bash
   ampy -p /dev/ttyUSB0 put boot.py
   ampy -p /dev/ttyUSB0 put main.py
   ampy -p /dev/ttyUSB0 put config.py
   ampy -p /dev/ttyUSB0 mkdir lib
   ampy -p /dev/ttyUSB0 put lib/ethernet.py lib/ethernet.py
   ```

3. Reset the board to run the application.

## Usage

The board will automatically:
1. Initialize Ethernet on boot
2. Connect using DHCP or static IP
3. Print the IP address
4. Enter the main loop

Add your application code in the main loop in `main.py`.
