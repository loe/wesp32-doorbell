"""Main application entry point for ESP32 with Ethernet."""

import time
import config
from lib.ethernet import EthernetManager


def main():
    print("Starting ESP32 Ethernet application...")

    # Initialize Ethernet
    eth = EthernetManager(config)

    try:
        print("Connecting to network", end="")
        eth.connect(timeout=30)

        ip_config = eth.ifconfig()
        print(f"IP Address: {ip_config[0]}")
        print(f"Subnet Mask: {ip_config[1]}")
        print(f"Gateway: {ip_config[2]}")
        print(f"DNS: {ip_config[3]}")

    except OSError as e:
        print(f"Failed to connect: {e}")
        return

    # Main application loop
    print("\nEntering main loop...")
    while True:
        if not eth.isconnected():
            print("Connection lost, reconnecting...")
            try:
                eth.connect()
            except OSError:
                print("Reconnection failed")

        # Add your application code here

        time.sleep(1)


if __name__ == "__main__":
    main()
