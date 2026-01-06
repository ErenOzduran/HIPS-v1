# EREN'S HIPS v1 (Host-Based Intrusion Prevention System)(BETA)

**Developer:** Eren Ozduran
**Language:** Python3
**License:** MIT

# Overview
HIPS v1 is a lightweight, behavior-based security tool designed for Linux systems. Unlike traditional signature-based detection systems, this tool monitors CPU usage anomalies in real-time. It detects processes consuming excessive resources (default >45%) and terminates them if they are not whitelisted.

This project demonstrates System Programming,Process Management and OOP Architecture in Python.

# Features
- **Real-Time Monitoring:** Scans active processes every 3 seconds.
- **Behavioral Analysis:** Detects anomalies based on CPU thresholds.
- **Automated Response (IPS):** Automatically kills malicious/runaway processes via `SIGKILL`.
- **Smart Whitelisting:** - **Static:** User-defined `config.json`.
- **Dynamic:** Protects critical system processes (ps, systemd, init, Xorg, etc.).
- **Self-Learning Mode:** Automatically whitelists high-CPU processes present at startup.
- **Logging:** Detailed event logging (`hips_log.txt`) for forensic analysis.

#Installation & Usage

### 1. Clone the Repository
```bash
git clone https://github.com/ErenOzduran/HIPS-v1.git
cd HIPS-v1
```

### 2. Run (Root Privileges Required)
The script requires `sudo` to terminate other processes.

```bash
sudo python3 Eren_HIPS_V1.PY
```

**Disclaimer**

This tool is intended for educational and defensive purposes. It performs aggressive process termination. Use with caution on production servers.
