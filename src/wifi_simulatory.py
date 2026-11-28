import random
import time


def simulate_wifi_scan():
    print("\n========== WiFiShield Wi-Fi Simulator ==========")

    networks = [
        {
            "name": "Public_WiFi",
            "authentication": "Open",
            "encryption": "None"
        },
        {
            "name": "Home_WiFi",
            "authentication": "WPA2",
            "encryption": "AES"
        },
        {
            "name": "Guest_Network",
            "authentication": "Open",
            "encryption": "None"
        }
    ]

    print("\nScanning nearby Wi-Fi networks...")
    time.sleep(2)

    for network in networks:
        print("\nWi-Fi Name:", network["name"])
        print("Authentication:", network["authentication"])
        print("Encryption:", network["encryption"])

        if network["encryption"] == "None":
            print("Risk Level: HIGH")
        else:
            print("Risk Level: LOW")

    print("\n========== Scan Completed ==========")


if __name__ == "__main__":
    simulate_wifi_scan()