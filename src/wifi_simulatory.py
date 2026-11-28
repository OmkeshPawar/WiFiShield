
import random
import time
import json
import uuid
from datetime import datetime, timezone


NETWORKS = [
    {
        "ssid": "Public_WiFi",
        "bssid": "02:00:00:00:00:01",
        "authentication": "Open",
        "encryption": "None"
    },
    {
        "ssid": "Home_WiFi",
        "bssid": "02:00:00:00:00:02",
        "authentication": "WPA2",
        "encryption": "AES"
    },
    {
        "ssid": "Guest_Network",
        "bssid": "02:00:00:00:00:03",
        "authentication": "Open",
        "encryption": "None"
    }
]


def generate_wifi_event():
    network = random.choice(NETWORKS)

    risk = (
        "HIGH"
        if network["encryption"] == "None"
        else "LOW"
    )

    event = {
        "event_id": str(uuid.uuid4()),
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "event_type": "wifi_security_scan",
        "ssid": network["ssid"],
        "bssid": network["bssid"],
        "authentication": network["authentication"],
        "encryption": network["encryption"],
        "risk_level": risk
    }

    return event


def simulate_wifi_events():
    print("========== WiFiShield Data Simulator ==========")

    for number in range(1, 6):
        event = generate_wifi_event()

        print(f"\nEvent {number}:")
        print(json.dumps(event, indent=4))

        time.sleep(2)

    print("\n========== Simulation Completed ==========")


if __name__ == "__main__":
    simulate_wifi_events()
