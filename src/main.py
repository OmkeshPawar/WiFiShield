
import socket
import subprocess
import platform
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

    system = platform.system()

    if system == "Windows":
        command = ["netsh", "wlan", "show", "interfaces"]

    elif system == "Linux":
        command = [
            "nmcli", "-t",
            "-f", "IN-USE,SSID,SIGNAL,SECURITY",
            "device", "wifi", "list"
        ]

    else:
        print("Operating system not supported.")
        return

    try:
        result = subprocess.run(
            command,
            capture_output=True,
            text=True,
            timeout=10
        )

        if result.returncode == 0:
            if system == "Windows":
                check_wifi_security(result.stdout, system)
            else:
                check_linux_wifi(result.stdout)

        else:
            print("Unable to retrieve Wi-Fi information.")
            if result.stderr.strip():
                print(result.stderr.strip())

    except FileNotFoundError:
        print("Wi-Fi scanning utility is unavailable.")
        print("This environment may not have direct access to Wi-Fi hardware.")

    except subprocess.TimeoutExpired:
        print("Wi-Fi scanning timed out.")

    except Exception as e:
        print("Error:", e)


def check_wifi_security(output, system):
    print("\n========== SECURITY ANALYSIS ==========")

    details = {}

    for line in output.splitlines():
        if ":" in line:
            key, value = line.split(":", 1)
            details[key.strip()] = value.strip()

    authentication = details.get("Authentication", "").lower()
    cipher = details.get("Cipher", "").lower()

    print("Authentication:", authentication or "Unknown")
    print("Encryption:", cipher or "Unknown")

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

    save_security_report(authentication, cipher, score, risk)


def check_linux_wifi(output):
    print("\n========== LINUX WI-FI ANALYSIS ==========")

    networks = []

    for line in output.splitlines():
        fields = line.split(":")

        if len(fields) >= 4:
            in_use = fields[0].strip()
            ssid = fields[1].strip()
            signal = fields[2].strip()
            security = fields[3].strip()

            if ssid:
                networks.append((in_use, ssid, signal, security))

    if not networks:
        print("No Wi-Fi networks found or Wi-Fi adapter unavailable.")
        return

    for in_use, ssid, signal, security in networks:
        print("\nWi-Fi Name:", ssid)
        print("Signal Strength:", signal + "%")
        print("Security:", security or "Open")

        if not security:
            print("Risk Level: HIGH")
        elif "wpa3" in security.lower():
            print("Risk Level: LOW")
        elif "wpa2" in security.lower():
            print("Risk Level: MODERATE")
        else:
            print("Risk Level: UNKNOWN")


def save_security_report(authentication, cipher, score, risk):
    print("\n========== SECURITY SCORE ==========")

    if score is not None:
        print("Security Score:", score, "/ 100")
    else:
        print("Security Score: Not available")

    print("Risk Level:", risk)

    report = f"""
========== WiFiShield Security Report ==========

Date: {datetime.now().strftime("%d-%m-%Y %H:%M:%S")}

Authentication: {authentication or "Unknown"}
Encryption: {cipher or "Unknown"}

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
