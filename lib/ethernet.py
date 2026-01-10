"""Ethernet connection management for ESP32 with LAN8720 PHY."""

import network
import time


class EthernetManager:
    def __init__(self, config):
        self.config = config
        self.lan = None

    def init(self):
        """Initialize the Ethernet interface."""
        self.lan = network.LAN(
            mdc=network.Pin(self.config.ETH_MDC_PIN),
            mdio=network.Pin(self.config.ETH_MDIO_PIN),
            power=network.Pin(self.config.ETH_POWER_PIN) if self.config.ETH_POWER_PIN >= 0 else None,
            phy_type=self.config.ETH_PHY_TYPE,
            phy_addr=self.config.ETH_PHY_ADDR,
            ref_clk_mode=self.config.ETH_REF_CLK_MODE,
        )
        return self.lan

    def connect(self, timeout=30):
        """Connect to the network and obtain an IP address."""
        if self.lan is None:
            self.init()

        self.lan.active(True)

        # Configure static IP if specified
        if self.config.STATIC_IP:
            self.lan.ifconfig((
                self.config.STATIC_IP,
                self.config.SUBNET_MASK,
                self.config.GATEWAY,
                self.config.DNS
            ))

        # Wait for link and IP
        start = time.time()
        while not self.lan.isconnected():
            if time.time() - start > timeout:
                raise OSError("Ethernet connection timeout")
            time.sleep(0.5)
            if self.config.DEBUG:
                print(".", end="")

        if self.config.DEBUG:
            print("\nEthernet connected!")
            print(f"IP: {self.ifconfig()[0]}")

        return True

    def disconnect(self):
        """Disconnect from the network."""
        if self.lan:
            self.lan.active(False)

    def isconnected(self):
        """Check if connected to the network."""
        return self.lan and self.lan.isconnected()

    def ifconfig(self):
        """Get current IP configuration."""
        if self.lan:
            return self.lan.ifconfig()
        return None
