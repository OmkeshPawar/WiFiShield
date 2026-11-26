
from socket import error
import tkinter as tk
from tkinter import ttk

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

# Scan function

def scan_wifi():
    import subprocess

    status.config(text="Network Status: Scanning...")
    score.config(text="Security Score: Checking...")
    risk.config(text="Risk Level: Checking...")

    try:
        result = subprocess.run(
            ["netsh", "wlan", "show", "interfaces"],
            capture_output=True,
            text=True,
            timeout=10
        )

        output = result.stdout

        authentication = ""
        cipher = ""

        for line in output.splitlines():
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
            risk.config(text="Risk Level: Unknown")
            return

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

        status.config(text="Network Status: Scan Completed")
        score.config(
            text=f"Security Score: {security_score} / 100"
        )
        risk.config(text=f"Risk Level: {risk_level}")
    
        if risk_level == "HIGH":
            recommendation.config(
            text="Safety Recommendation: Avoid banking and sensitive activities on this network."
    )

        elif risk_level == "MODERATE":
            recommendation.config(
            text="Safety Recommendation: Use HTTPS websites and a trusted VPN."
    )

        elif risk_level == "LOW":
            recommendation.config(
            text="Safety Recommendation: Strong Wi-Fi encryption detected. Stay cautious."
    )

        else:
            recommendation.config(
            text="Safety Recommendation: Unable to determine network safety."
    )

    except Exception as error:
        status.config(text="Network Status: Scan Failed")
        score.config(text="Security Score: -- / 100")
        risk.config(text="Risk Level: Unknown")
        print("Error:", error)


# Scan button
scan_button = tk.Button(
    root,
    text="SCAN WI-FI",
    font=("Arial", 16, "bold"),
    bg="#0284c7",
    fg="white",
    activebackground="#0369a1",
    width=20,
    pady=12,
    command=scan_wifi
)
scan_button.pack(pady=15)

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
