
import tkinter as tk
import socket
import subprocess
from datetime import datetime
from tkinter import messagebox


# ==============================
# INTERNET CONNECTION CHECKER
# ==============================

def check_internet():
    try:
        socket.create_connection(
            ("8.8.8.8", 53),
            timeout=3
        ).close()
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


# ==============================
# HEADING
# ==============================

title = tk.Label(
    root,
    text="WiFiShield",
    font=("Arial", 30, "bold"),
    fg="#38bdf8",
    bg="#080b18"
)
title.pack(pady=(15, 3))

subtitle = tk.Label(
    root,
    text="PUBLIC WI-FI SECURITY SCANNER",
    font=("Arial", 11, "bold"),
    fg="#a78bfa",
    bg="#080b18"
)
subtitle.pack(pady=5)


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

# Network Status Header
status_card = tk.Frame(
    dashboard,
    bg="#17243a",
    padx=15,
    pady=12
)
status_card.grid(
    row=0,
    column=0,
    columnspan=2,
    sticky="ew",
    pady=8
)

status = tk.Label(
    status_card,
    text="Network Status: Not Scanned",
    font=("Arial", 16, "bold"),
    fg="#38bdf8",
    bg="#17243a"
)
status.pack()


# Wi-Fi Name Card
wifi_card = tk.Frame(
    dashboard,
    bg="#17243a",
    padx=15,
    pady=15
)
wifi_card.grid(
    row=1,
    column=0,
    sticky="nsew",
    padx=7,
    pady=7
)

wifi_name = tk.Label(
    wifi_card,
    text="Wi-Fi Name: Not Detected",
    font=("Arial", 13, "bold"),
    fg="#38bdf8",
    bg="#17243a",
    wraplength=280
)
wifi_name.pack()


# Signal Strength Card
signal_card = tk.Frame(
    dashboard,
    bg="#17243a",
    padx=15,
    pady=15
)
signal_card.grid(
    row=1,
    column=1,
    sticky="nsew",
    padx=7,
    pady=7
)

signal_strength = tk.Label(
    signal_card,
    text="Signal Strength: Not Detected",
    font=("Arial", 13, "bold"),
    bg="#17243a",
    fg="#38bdf8"
)
signal_strength.pack()


# Internet Status Card
internet_card = tk.Frame(
    dashboard,
    bg="#17243a",
    padx=15,
    pady=15
)
internet_card.grid(
    row=2,
    column=0,
    sticky="nsew",
    padx=7,
    pady=7
)

internet_status = tk.Label(
    internet_card,
    text="Internet Status: Not Checked",
    font=("Arial", 13, "bold"),
    fg="#facc15",
    bg="#17243a"
)
internet_status.pack()


# Security Score Card
score_card = tk.Frame(
    dashboard,
    bg="#17243a",
    padx=15,
    pady=15
)
score_card.grid(
    row=2,
    column=1,
    sticky="nsew",
    padx=7,
    pady=7
)

score = tk.Label(
    score_card,
    text="Security Score: -- / 100",
    font=("Arial", 17, "bold"),
    fg="#38bdf8",
    bg="#17243a"
)
score.pack()


# Risk Level Card
risk_card = tk.Frame(
    dashboard,
    bg="#17243a",
    padx=15,
    pady=15
)
risk_card.grid(
    row=3,
    column=0,
    sticky="nsew",
    padx=7,
    pady=7
)

risk = tk.Label(
    risk_card,
    text="Risk Level: Unknown",
    font=("Arial", 15, "bold"),
    fg="#facc15",
    bg="#17243a"
)
risk.pack()


# Recommendation Card
recommendation_card = tk.Frame(
    dashboard,
    bg="#17243a",
    padx=15,
    pady=15
)
recommendation_card.grid(
    row=3,
    column=1,
    sticky="nsew",
    padx=7,
    pady=7
)

recommendation = tk.Label(
    recommendation_card,
    text="Safety Recommendation: Waiting for scan",
    font=("Arial", 11),
    fg="#facc15",
    bg="#17243a",
    wraplength=300
)
recommendation.pack()


# Equal Column Sizes
dashboard.grid_columnconfigure(0, weight=1)
dashboard.grid_columnconfigure(1, weight=1)


# ==============================
# SCAN DATA STORAGE
# ==============================

last_scan = {}


# ==============================
# UPDATE INTERNET STATUS
# ==============================

def update_internet_status():

    internet_status.config(
        text="Internet Status: Checking...",
        fg="#facc15"
    )

    root.update_idletasks()

    if check_internet():
        internet_status.config(
            text="Internet Status: CONNECTED",
            fg="#22c55e"
        )
    else:
        internet_status.config(
            text="Internet Status: DISCONNECTED",
            fg="#ef4444"
        )


# Automatic Internet Checking
def auto_update_internet_status():

    update_internet_status()

    root.after(
        5000,
        auto_update_internet_status
    )


# Refresh Internet Button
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
    row=4,
    column=0,
    columnspan=2,
    pady=12
)


# ==============================
# SCAN WI-FI FUNCTION
# ==============================

def scan_wifi():

    global last_scan

    status.config(
        text="Network Status: Scanning..."
    )

    score.config(
        text="Security Score: Checking..."
    )

    risk.config(
        text="Risk Level: Checking..."
    )

    update_internet_status()

    try:

        result = subprocess.run(
            ["netsh", "wlan", "show", "interfaces"],
            capture_output=True,
            text=True,
            timeout=10
        )

        authentication = ""
        cipher = ""
        ssid = ""
        signal = ""

        # Extract Wi-Fi Information
        for line in result.stdout.splitlines():

            if ":" in line:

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

        # Display Wi-Fi Name
        wifi_name.config(
            text=f"Wi-Fi Name: {ssid if ssid else 'Not Detected'}"
        )

        # Display Signal Strength
        signal_strength.config(
            text="Signal Strength: Not Detected",
            fg="#94a3b8"
        )

        signal_value = None
        signal_quality = "Unknown"

        if signal:

            try:
                signal_value = int(
                    signal.replace("%", "").strip()
                )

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

                signal_strength.config(
                    text=f"Signal Strength: {signal_value}% ({signal_quality})",
                    fg=signal_color
                )

            except ValueError:
                signal_value = None

        # Check Wi-Fi Connection
        if not authentication:

            status.config(
                text="Network Status: No Wi-Fi found"
            )

            score.config(
                text="Security Score: -- / 100"
            )

            risk.config(
                text="Risk Level: Unknown",
                fg="#94a3b8"
            )

            recommendation.config(
                text="Safety Recommendation: Connect to a Wi-Fi network first."
            )

            return

        # ==============================
        # SECURITY SCORE CALCULATION
        # ==============================

        if "open" in authentication and "none" in cipher:

            security_score = 0
            risk_level = "HIGH"

        elif "wpa3" in authentication:

            security_score = 100
            risk_level = "LOW"

        elif "wpa2" in authentication:

            security_score = 80
            risk_level = "MODERATE"

        elif "wpa" in authentication:

            security_score = 60
            risk_level = "MODERATE"

        else:

            security_score = 0
            risk_level = "UNKNOWN"

        # Update Dashboard
        status.config(
            text="Network Status: Scan Completed"
        )

        score.config(
            text=f"Security Score: {security_score} / 100"
        )

        # ==============================
        # RISK LEVEL AND RECOMMENDATIONS
        # ==============================

        if risk_level == "HIGH":

            risk_color = "#ef4444"

            message = (
                "Avoid banking and sensitive activities "
                "on this network."
            )

        elif risk_level == "MODERATE":

            risk_color = "#facc15"

            message = (
                "Use HTTPS websites and a trusted VPN."
            )

        elif risk_level == "LOW":

            risk_color = "#22c55e"

            message = (
                "Strong Wi-Fi encryption detected. "
                "Stay cautious."
            )

        else:

            risk_color = "#94a3b8"

            message = (
                "Unable to determine network safety."
            )

        risk.config(
            text=f"Risk Level: {risk_level}",
            fg=risk_color
        )

        recommendation.config(
            text=f"Safety Recommendation: {message}"
        )

        # Save Scan Information
        last_scan = {

            "date": datetime.now().strftime(
                "%d-%m-%Y %H:%M:%S"
            ),

            "wifi_name": ssid,

            "signal": (
                f"{signal_value}% ({signal_quality})"
                if signal_value is not None
                else "Not Detected"
            ),

            "internet": internet_status.cget("text"),

            "score": security_score,

            "risk": risk_level,

            "recommendation": message
        }

    except Exception as error:

        status.config(
            text="Network Status: Scan Failed"
        )

        score.config(
            text="Security Score: -- / 100"
        )

        risk.config(
            text="Risk Level: Unknown",
            fg="#94a3b8"
        )

        recommendation.config(
            text="Safety Recommendation: Unable to complete scan."
        )

        print("Error:", error)


# ==============================
# SAVE REPORT FUNCTION
# ==============================

def save_report():

    if not last_scan:

        messagebox.showwarning(
            "No Scan Available",
            "Please scan Wi-Fi before saving a report."
        )

        return

    report = f"""
========== WiFiShield Security Report ==========

Scan Date: {last_scan['date']}

Wi-Fi Name: {last_scan['wifi_name']}

Signal Strength: {last_scan['signal']}

{last_scan['internet']}

Security Score: {last_scan['score']} / 100

Risk Level: {last_scan['risk']}

Safety Recommendation:
{last_scan['recommendation']}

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

        messagebox.showerror(
            "Save Error",
            str(error)
        )


# ==============================
# MAIN SCAN BUTTON
# ==============================

scan_button = tk.Button(
    root,
    text="SCAN WI-FI",
    font=("Arial", 17, "bold"),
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

scan_button.pack(pady=8)


# ==============================
# SAVE REPORT BUTTON
# ==============================

report_button = tk.Button(
    root,
    text="SAVE SECURITY REPORT",
    font=("Arial", 13, "bold"),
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

report_button.pack(pady=5)


# ==============================
# FOOTER
# ==============================

footer = tk.Label(
    root,
    text="WiFiShield | Byte Warriors | Configure 2026",
    font=("Arial", 10),
    fg="#94a3b8",
    bg="#080b18"
)

footer.pack(
    side="bottom",
    pady=8
)


# ==============================
# START APPLICATION
# ==============================

auto_update_internet_status()

root.mainloop()
