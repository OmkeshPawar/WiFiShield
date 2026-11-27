import tkinter as tk
import socket
import subprocess
from datetime import datetime
from tkinter import messagebox

# Main window
root = tk.Tk()
root.title("WiFiShield - Public Wi-Fi Safety")
root.geometry("800x600")
root.configure(bg="#101827")

# Heading
title = tk.Label(
    root,
    text="WiFiShield",
    font=("Arial", 28, "bold"),
    fg="#38bdf8",
    bg="#101827"
)
title.pack(pady=(30, 5))

subtitle = tk.Label(
    root,
    text="Public Wi-Fi Security Scanner",
    font=("Arial", 12),
    fg="white",
    bg="#101827"
)
subtitle.pack(pady=5)

# Dashboard
dashboard = tk.Frame(root, bg="#1e293b", padx=30, pady=30)
dashboard.pack(pady=35, padx=40, fill="x")

status = tk.Label(
    dashboard,
    text="Network Status: Not Scanned",
    font=("Arial", 16, "bold"),
    fg="white",
    bg="#1e293b"
)
status.pack(pady=15)
internet_status = tk.Label(
    dashboard,
    text="Internet Status: Not Checked",
    font=("Arial", 14, "bold"),
    fg="#facc15",
    bg="#1e293b"
)
internet_status.pack(pady=15)
score = tk.Label(
    dashboard,
    text="Security Score: -- / 100",
    font=("Arial", 20, "bold"),
    fg="#38bdf8",
    bg="#1e293b"
)
score.pack(pady=15)

risk = tk.Label(
    dashboard,
    text="Risk Level: Unknown",
    font=("Arial", 16),
    fg="#facc15",
    bg="#1e293b"
)
risk.pack(pady=15)

recommendation = tk.Label(
    dashboard,
    text="Safety Recommendation: Waiting for scan",
    font=("Arial", 12),
    fg="#facc15",
    bg="#1e293b",
    wraplength=600
)
recommendation.pack(pady=15)
last_scan = {}

# Scan function


def scan_wifi():
    global last_scan
    # Update dashboard
    status.config(text="Network Status: Scanning...")
    score.config(text="Security Score: Checking...")
    risk.config(text="Risk Level: Checking...")
    internet_status.config(
        text="Internet Status: Checking...",
        fg="#facc15"
    )

    # Check internet connection
    try:
        with socket.create_connection(("1.1.1.1", 53), timeout=3):
            internet_status.config(
                text="Internet Status: Connected",
                fg="#22c55e"
            )
    except OSError:
        internet_status.config(
            text="Internet Status: No Internet",
            fg="#ef4444"
        )

    # Check Wi-Fi security
    try:
        result = subprocess.run(
            ["netsh", "wlan", "show", "interfaces"],
            capture_output=True,
            text=True,
            timeout=10
        )

        authentication = ""
        cipher = ""

        for line in result.stdout.splitlines():
            if ":" in line:
                key, value = line.split(":", 1)
                key = key.strip().lower()
                value = value.strip()

                if key == "authentication":
                    authentication = value.lower()

                elif key == "cipher":
                    cipher = value.lower()

        if not authentication:
            status.config(text="Network Status: No Wi-Fi found")
            score.config(text="Security Score: -- / 100")
            risk.config(text="Risk Level: Unknown", fg="#94a3b8")
            recommendation.config(
                text="Safety Recommendation: Connect to a Wi-Fi network first."
            )
            return

        # Calculate security score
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

        # Update dashboard
        status.config(text="Network Status: Scan Completed")
        score.config(
            text=f"Security Score: {security_score} / 100"
        )

        # Risk indicator colour
        if risk_level == "HIGH":
            risk_color = "#ef4444"
            message = "Avoid banking and sensitive activities on this network."

        elif risk_level == "MODERATE":
            risk_color = "#facc15"
            message = "Use HTTPS websites and a trusted VPN."

        elif risk_level == "LOW":
            risk_color = "#22c55e"
            message = "Strong Wi-Fi encryption detected. Stay cautious."

        else:
            risk_color = "#94a3b8"
            message = "Unable to determine network safety."

        risk.config(
            text=f"Risk Level: {risk_level}",
            fg=risk_color
        )

        recommendation.config(
            text=f"Safety Recommendation: {message}"
        )
        last_scan = {
            "date": datetime.now().strftime("%d-%m-%Y %H:%M:%S"),
            "internet": internet_status.cget("text"),
            "score": security_score,
            "risk": risk_level,
            "recommendation": message
        }
    except Exception as error:
        status.config(text="Network Status: Scan Failed")
        score.config(text="Security Score: -- / 100")
        risk.config(text="Risk Level: Unknown", fg="#94a3b8")
        recommendation.config(
            text="Safety Recommendation: Unable to complete scan."
        )
        print("Error:", socket.error)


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
{last_scan['internet']}

Security Score: {last_scan['score']} / 100
Risk Level: {last_scan['risk']}

Safety Recommendation:
{last_scan['recommendation']}

=================================================
"""

    try:
        with open("wifi_security_report.txt", "w", encoding="utf-8") as file:
            file.write(report)

        messagebox.showinfo(
            "Report Saved",
            "Your WiFiShield security report was saved successfully!"
        )

    except OSError as error:
        messagebox.showerror("Save Error", str(error))


# Scan button
scan_button = tk.Button(
    root,
    text="🔍  SCAN WI-FI",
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
scan_button.pack(pady=15)

# Save Report button
report_button = tk.Button(
    root,
    text="📄  SAVE REPORT",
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
report_button.pack(pady=10)


# Footer
footer = tk.Label(
    root,
    text="WiFiShield | Byte Warriors | Configure 2026",
    font=("Arial", 10),
    fg="#94a3b8",
    bg="#101827"
)
footer.pack(side="bottom", pady=20)

root.mainloop()
