import socket
import subprocess
from unittest import result
from datetime import datetime

def check_internet():
    print("\nChecking Internet Connection...")

    try:
        socket.create_connection(("1.1.1.1", 53), timeout=3)
        print("Internet Status: Connected")

    except OSError:
        print("Internet Status: Not Connected")


def check_network_adapters():
    print("\nChecking Network Adapters...")

    try:
        result = subprocess.run(
            ["netsh", "wlan", "show", "interfaces"],
            capture_output=True,
            text=True
        )

        check_wifi_security(result.stdout)
    except Exception as e:
        print("Error:", e)
from random import choice
import socket

def check_internet():
    print("\nChecking Internet Connection...")

    try:
        socket.create_connection(("1.1.1.1", 53), timeout=3)
        print("Internet Status: Connected")

    except OSError:
        print("Internet Status: Not Connected")



def check_wifi_security(output):
    print("\n========== SECURITY ANALYSIS ==========")

    details = {}

    for line in output.splitlines():
        if ":" in line:
            key, value = line.split(":", 1)
            details[key.strip()] = value.strip()

    authentication = details.get("Authentication", "").lower()
    cipher = details.get("Cipher", "").lower()

    print("Authentication:", authentication)
    print("Encryption:", cipher)

    if authentication == "open" and cipher == "none":
        score = 0
        risk = "HIGH"

    elif "wpa3" in authentication:
        score = 100
        risk = "LOW"

    elif "wpa2" in authentication:
        score = 80
        risk = "MODERATE"

    elif "wpa" in authentication:
        score = 60
        risk = "MODERATE"

    else:
        score = None
        risk = "UNKNOWN"

    print("\n========== SECURITY SCORE ==========")

    if score is not None:
        print("Security Score:", score, "/ 100")
        print("Risk Level:", risk)
    else:
        print("Security Score: Not available")
        print("Risk Level: Unknown")
    report = f"""
========== WiFiShield Security Report ==========

Date: {datetime.now().strftime("%d-%m-%Y %H:%M:%S")}

Authentication: {authentication}
Encryption: {cipher}

Security Score: {score if score is not None else "Not rated"}/100
Risk Level: {risk}

================================================
"""

    with open("wifi_security_report.txt", "w", encoding="utf-8") as file:
        file.write(report)

    print("\nSecurity report saved successfully!")

def main():
    print("================================")
    print("          WiFiShield")
    print("    Public Wi-Fi Safety Tool")
    print("================================")

    while True:
        print("\n========== MAIN MENU ==========")
        print("1. Check Wi-Fi Connection")
        print("2. Public Wi-Fi Safety Tips")
        print("3. About WiFiShield")
        print("4. Exit")

        choice = input("\nEnter your choice (1-4): ").strip()

        if choice == "1":
            print("\nChecking Network Connection...")

            try:
                hostname = socket.gethostname()
                ip_address = socket.gethostbyname(hostname)

                print("Device Name:", hostname)
                print("Local IP Address:", ip_address)

            except OSError:
                print("Unable to detect network information.")

            check_internet()
            check_network_adapters()

        elif choice == "2":
            print("\nPublic Wi-Fi Safety Tips:")
            print("- Avoid online banking on public Wi-Fi.")
            print("- Use HTTPS websites.")
            print("- Use a trusted VPN.")
            print("- Never share sensitive information.")

        elif choice == "3":
            print("\nWiFiShield is a cybersecurity project.")
            print("It helps users stay safe on public Wi-Fi.")

        elif choice == "4":
            print("\nThank you for using WiFiShield!")
            break

        else:
            print("\nInvalid choice! Please enter 1, 2, 3 or 4.")


if __name__ == "__main__":
    main()
