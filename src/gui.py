import tkinter as tk
import socket
import subprocess
from datetime import datetime
from tkinter import messagebox


# ==============================
# INTERNET CONNECTION CHECK
# ==============================

def check_internet():
    try:
        socket.create_connection(("8.8.8.8", 53), timeout=3).close()
        return True
    except OSError:
        return False


# ==============================
# MAIN WINDOW
# ==============================

root = tk.Tk()
root.title("WiFiShield - Public Wi-Fi Safety")
root.geometry("950x800")
root.minsize(800, 700)
root.configure(bg="#080b18")

last_scan = {}


# ==============================
# HEADER
# ==============================

title = tk.Label(
    root,
    text="WiFiShield",
    font=("Arial", 28, "bold"),
    fg="#38bdf8",
    bg="#080b18"
)
title.pack(pady=(18, 4))

subtitle = tk.Label(
    root,
    text="Public Wi-Fi Security Scanner",
    font=("Arial", 12),
    fg="#cbd5e1",
    bg="#080b18"
)
subtitle.pack(pady=(0, 12))


# ==============================
# DASHBOARD
# ==============================

dashboard = tk.Frame(
    root,
    bg="#080b18",
    padx=25,
    pady=10
)
dashboard.pack(fill="both", expand=True, padx=20)


def create_card(parent, row, column, columnspan=1):
    card = tk.Frame(
        parent,
        bg="#17243a",
        padx=15,
        pady=14,
        highlightthickness=1,
        highlightbackground="#263b5b"
    )
    card.grid(
        row=row,
        column=column,
        columnspan=columnspan,
        sticky="nsew",
        padx=7,
        pady=7
    )
    return card


# Network status
status_card = create_card(dashboard, 0, 0, 2)
status = tk.Label(
    status_card,
    text="Network Status: Not Scanned",
    font=("Arial", 16, "bold"),
    fg="#38bdf8",
    bg="#17243a"
)
status.pack()

# Wi-Fi name
wifi_card = create_card(dashboard, 1, 0)
wifi_name = tk.Label(
    wifi_card,
    text="Wi-Fi Name: Not Detected",
    font=("Arial", 13, "bold"),
    fg="#38bdf8",
    bg="#17243a",
    wraplength=350
)
wifi_name.pack()

# Signal strength
signal_card = create_card(dashboard, 1, 1)
signal_strength = tk.Label(
    signal_card,
    text="Signal Strength: Not Detected",
    font=("Arial", 13, "bold"),
    fg="#38bdf8",
    bg="#17243a",
    wraplength=350
)
signal_strength.pack()

# Internet status
internet_card = create_card(dashboard, 2, 0)
internet_status = tk.Label(
    internet_card,
    text="Internet Status: Not Checked",
    font=("Arial", 13, "bold"),
    fg="#facc15",
    bg="#17243a"
)
internet_status.pack()

# Security score
score_card = create_card(dashboard, 2, 1)
score = tk.Label(
    score_card,
    text="Security Score: -- / 100",
    font=("Arial", 17, "bold"),
    fg="#38bdf8",
    bg="#17243a"
)
score.pack()

# Risk level
risk_card = create_card(dashboard, 3, 0)
risk = tk.Label(
    risk_card,
    text="Risk Level: Unknown",
    font=("Arial", 15, "bold"),
    fg="#facc15",
    bg="#17243a"
)
risk.pack()

# Recommendation
recommendation_card = create_card(dashboard, 3, 1)
recommendation = tk.Label(
    recommendation_card,
    text="Safety Recommendation: Waiting for scan",
    font=("Arial", 11),
    fg="#facc15",
    bg="#17243a",
    wraplength=350,
    justify="center"
)
recommendation.pack()

# Authentication
authentication_card = create_card(dashboard, 4, 0)
authentication_label = tk.Label(
    authentication_card,
    text="Authentication: Not Detected",
    font=("Arial", 12, "bold"),
    fg="#c4b5fd",
    bg="#17243a",
    wraplength=350
)
authentication_label.pack()

# Encryption cipher
cipher_card = create_card(dashboard, 4, 1)
cipher_label = tk.Label(
    cipher_card,
    text="Encryption: Not Detected",
    font=("Arial", 12, "bold"),
    fg="#c4b5fd",
    bg="#17243a",
    wraplength=350
)
cipher_label.pack()

dashboard.grid_columnconfigure(0, weight=1)
dashboard.grid_columnconfigure(1, weight=1)


# ==============================
# INTERNET STATUS FUNCTIONS
# ==============================

def update_internet_status():
    internet_status.config(
        text="Internet Status: Checking...",
        fg="#facc15"
    )

    root.update_idletasks()

    if check_internet():
        internet_status.config(
            text="Internet Status: Connected",
            fg="#22c55e"
        )
    else:
        internet_status.config(
            text="Internet Status: Not Connected",
            fg="#ef4444"
        )

def auto_update_internet_status():
    update_internet_status()
    root.after(5000, auto_update_internet_status)


# Refresh internet button
refresh_button = tk.Button(
    dashboard,
    text="REFRESH INTERNET STATUS",
    font=("Arial", 11, "bold"),
    bg="#7c3aed",
    fg="white",
    activebackground="#6d28d9",
    activeforeground="white",
    width=27,
    height=2,
    relief="flat",
    cursor="hand2",
    command=update_internet_status
)
refresh_button.grid(
    row=5,
    column=0,
    columnspan=2,
    pady=12
)


# ==============================
# SCAN WI-FI FUNCTION
# ==============================

def scan_wifi():
    global last_scan
    last_scan = {}

    status.config(text="Network Status: Scanning...")
    score.config(text="Security Score: Checking...")
    risk.config(text="Risk Level: Checking...", fg="#facc15")
    recommendation.config(
        text="Safety Recommendation: Analyzing network..."
    )

    root.update_idletasks()
    update_internet_status()

    try:
        result = subprocess.run(
            ["netsh", "wlan", "show", "interfaces"],
            capture_output=True,
            text=True,
            timeout=10,
            check=False
        )

        if result.returncode != 0:
            raise RuntimeError(
                result.stderr.strip() or "Windows could not read Wi-Fi details."
            )

        authentication = ""
        cipher = ""
        ssid = ""
        signal = ""

        # Read Wi-Fi information reported by Windows.
        for line in result.stdout.splitlines():
            if ":" not in line:
                continue

            key, value = line.split(":", 1)
            key = key.strip().lower()
            value = value.strip()

            if key == "ssid":
                ssid = value
            elif key == "authentication":
                authentication = value.lower()
            elif key == "cipher":
                cipher = value.lower()
            elif key == "signal":
                signal = value

        wifi_name.config(
            text=f"Wi-Fi Name: {ssid if ssid else 'Not Detected'}"
        )
        authentication_label.config(
            text=(
                f"Authentication: {authentication.upper()}"
                if authentication else "Authentication: Not Detected"
            )
        )
        cipher_label.config(
            text=(
                f"Encryption: {cipher.upper()}"
                if cipher else "Encryption: Not Detected"
            )
        )

        # Signal quality
        signal_value = None
        signal_quality = "Unknown"
        signal_color = "#94a3b8"

        if signal:
            try:
                signal_value = int(signal.replace("%", "").strip())
                signal_value = max(0, min(100, signal_value))

                if signal_value >= 80:
                    signal_quality = "Excellent"
                    signal_color = "#22c55e"
                elif signal_value >= 60:
                    signal_quality = "Good"
                    signal_color = "#38bdf8"
                elif signal_value >= 40:
                    signal_quality = "Fair"
                    signal_color = "#f97316"
                else:
                    signal_quality = "Weak"
                    signal_color = "#ef4444"
            except ValueError:
                signal_value = None

        signal_strength.config(
            text=(
                f"Signal Strength: {signal_value}% ({signal_quality})"
                if signal_value is not None
                else "Signal Strength: Not Detected"
            ),
            fg=signal_color
        )

        # No connected Wi-Fi or no authentication data
        if not ssid or not authentication:
            status.config(text="Network Status: No Wi-Fi details found")
            score.config(text="Security Score: -- / 100")
            risk.config(text="Risk Level: Unknown", fg="#94a3b8")
            recommendation.config(
                text="Safety Recommendation: Connect to Wi-Fi and scan again."
            )
            last_scan = {}
            return

        # ==============================
        # SECURITY SCORE CALCULATION
        # ==============================

        auth = authentication.lower()
        encryption = cipher.lower()

        if "wep" in auth or "wep" in encryption:
            security_score = 20
            risk_level = "VERY HIGH"
            risk_color = "#dc2626"
            message = (
                "WEP is outdated and weak. Avoid this network and use "
                "a network protected by WPA2-AES or WPA3."
            )

        elif "open" in auth or encryption in ("none", "not supported"):
            security_score = 0
            risk_level = "CRITICAL"
            risk_color = "#ef4444"
            message = (
                "No Wi-Fi encryption was reported. Avoid banking and "
                "sensitive activities on this network."
            )

        elif "wpa3" in auth:
            security_score = 95
            risk_level = "LOW"
            risk_color = "#22c55e"
            message = (
                "WPA3 authentication was detected. Keep devices updated "
                "and continue safe browsing practices."
            )

        elif "wpa2" in auth and not encryption:
            security_score = 0
            risk_level = "UNKNOWN"
            risk_color = "#94a3b8"
            message = (
                "Authentication was detected, but encryption details were not "
                "reported. Wi-Fi safety cannot be confirmed."
            )

        elif "wpa2" in auth and "tkip" in encryption:
            security_score = 45
            risk_level = "HIGH"
            risk_color = "#f97316"
            message = (
                "WPA2 with TKIP was detected. Prefer WPA2 with AES/CCMP "
                "or WPA3."
            )

        elif "wpa2" in auth:
            security_score = 80
            risk_level = "MODERATE"
            risk_color = "#facc15"
            message = (
                "WPA2 authentication was detected. Use HTTPS websites, "
                "keep your device updated, and consider a trusted VPN "
                "on public networks."
            )

        elif "wpa" in auth:
            security_score = 45
            risk_level = "HIGH"
            risk_color = "#f97316"
            message = (
                "Older WPA security was detected. Prefer WPA2-AES or WPA3."
            )

        else:
            security_score = 0
            risk_level = "UNKNOWN"
            risk_color = "#94a3b8"
            message = (
                "Wi-Fi security could not be classified. Check the router's "
                "security settings before using this network."
            )

        # ==============================
        # UPDATE DASHBOARD
        # ==============================

        status.config(text="Network Status: Scan Completed")
        score.config(
            text=f"Security Score: {security_score} / 100"
        )
        risk.config(
            text=f"Risk Level: {risk_level}",
            fg=risk_color
        )
        recommendation.config(
            text=f"Safety Recommendation: {message}"
        )

        # Save the latest scan for the report.
        last_scan = {
            "date": datetime.now().strftime("%d-%m-%Y %H:%M:%S"),
            "wifi_name": ssid,
            "authentication": authentication,
            "cipher": cipher if cipher else "Not reported",
            "signal": (
                f"{signal_value}% ({signal_quality})"
                if signal_value is not None else "Not detected"
            ),
            "internet": internet_status.cget("text"),
            "score": security_score,
            "risk": risk_level,
            "recommendation": message
        }

    except (subprocess.TimeoutExpired, OSError, RuntimeError, ValueError) as error:
        status.config(text="Network Status: Scan Failed")
        score.config(text="Security Score: -- / 100")
        risk.config(text="Risk Level: Unknown", fg="#94a3b8")
        recommendation.config(
            text="Safety Recommendation: Unable to complete scan. "
                 "Check your Wi-Fi connection and try again."
        )
        print("WiFiShield scan error:", error)

    except Exception as error:
        status.config(text="Network Status: Scan Failed")
        score.config(text="Security Score: -- / 100")
        risk.config(text="Risk Level: Unknown", fg="#94a3b8")
        recommendation.config(
            text="Safety Recommendation: An unexpected error occurred."
        )
        print("Unexpected WiFiShield error:", error)


# ==============================
# SAVE REPORT FUNCTION
# ==============================

def save_report():
    if not last_scan:
        messagebox.showwarning(
            "No Scan Available",
            "Please complete a Wi-Fi scan before saving a report."
        )
        return

    report = f"""
========== WiFiShield Security Report ==========

Scan Date: {last_scan['date']}
Wi-Fi Name: {last_scan['wifi_name']}
Authentication: {last_scan['authentication']}
Encryption: {last_scan['cipher']}
Signal Strength: {last_scan['signal']}
{last_scan['internet']}

Security Score: {last_scan['score']} / 100
Risk Level: {last_scan['risk']}

Safety Recommendation:
{last_scan['recommendation']}

Note: This score is a basic assessment based on Wi-Fi
authentication and encryption details reported by Windows.
It is not a complete network security audit.

=================================================
"""

    try:
        with open(
            "wifi_security_report.txt",
            "w",
            encoding="utf-8"
        ) as file:
            file.write(report)

        messagebox.showinfo(
            "Report Saved",
            "Your WiFiShield security report was saved successfully!"
        )

    except OSError as error:
        messagebox.showerror("Save Error", str(error))


# ==============================
# MAIN ACTION BUTTONS
# ==============================

scan_button = tk.Button(
    root,
    text="SCAN WI-FI",
    font=("Arial", 18, "bold"),
    bg="#0284c7",
    fg="white",
    activebackground="#0369a1",
    activeforeground="white",
    width=20,
    height=2,
    relief="flat",
    cursor="hand2",
    command=scan_wifi
)
scan_button.pack(pady=(8, 6))

report_button = tk.Button(
    root,
    text="SAVE SECURITY REPORT",
    font=("Arial", 14, "bold"),
    bg="#16a34a",
    fg="white",
    activebackground="#15803d",
    activeforeground="white",
    width=24,
    height=2,
    relief="flat",
    cursor="hand2",
    command=save_report
)
report_button.pack(pady=6)

footer = tk.Label(
    root,
    text="WiFiShield | Byte Warriors | Configure 2026",
    font=("Arial", 10),
    fg="#94a3b8",
    bg="#080b18"
)
footer.pack(side="bottom", pady=10)


# Start automatic internet checking and the application.
auto_update_internet_status()
root.mainloop()
