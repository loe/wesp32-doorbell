# ESP32 Ethernet Configuration

# Network settings
STATIC_IP = None  # Set to "192.168.1.100" for static IP, None for DHCP
SUBNET_MASK = "255.255.255.0"
GATEWAY = "192.168.1.1"
DNS = "8.8.8.8"

# Ethernet PHY settings (for LAN8720 on wESP32)
ETH_PHY_TYPE = 0  # 0 = LAN8720, 1 = RTL8201, 2 = DP83848, 3 = IP101
ETH_PHY_ADDR = 0  # PHY address (usually 0 or 1)
ETH_MDC_PIN = 23  # MDC pin
ETH_MDIO_PIN = 18  # MDIO pin
ETH_POWER_PIN = -1  # Power enable pin (-1 if not used)
ETH_REF_CLK_MODE = 0  # 0 = input, 1 = output (GPIO0)

# Application settings
DEBUG = True
