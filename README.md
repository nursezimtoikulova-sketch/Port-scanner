
# 🔍 Port Scanner — CLI Project

![Python](https://img.shields.io/badge/Python-3.14-blue?style=for-the-badge&logo=python&logoColor=white)
![Platform](https://img.shields.io/badge/Platform-WSL%20Ubuntu-orange?style=for-the-badge&logo=ubuntu&logoColor=white)
![TCP](https://img.shields.io/badge/Protocol-TCP-blue?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Completed-brightgreen?style=for-the-badge)

---

## 🎯 Objective

This project is a **CLI Network Port Scanner** built with **Python**,
running on **WSL Ubuntu**. It scans target hosts for open ports,
identifies running services, and grabs service banners.

This tool mirrors the functionality of **nmap** and is designed
to strengthen practical skills in **network reconnaissance**,
**port scanning**, and **service detection** —
core competencies for a **SOC Analyst** role.

---

## 🧠 Skills Learned

- Understanding of **TCP port scanning** methodology
- How to detect **open, closed ports** on remote hosts
- Service identification through **port-to-service mapping**
- **Banner grabbing** — extracting service version information
- Building a **multi-threaded CLI tool** with Python
- Using **concurrent.futures** for fast parallel scanning
- Understanding **network sockets** at low level (socket library)
- Critical thinking applied to **real network reconnaissance**

---

## 🛠️ Tools Used

| Tool        | Purpose                                    |
|-------------|--------------------------------------------|
| Python 3.14 | Main programming language                  |
| socket      | Low-level TCP connection and port scanning |
| concurrent  | Multi-threaded parallel port scanning      |
| Rich        | Colored terminal output and tables         |
| Click       | CLI argument handling                      |
| WSL Ubuntu  | Linux environment on Windows 11            |
| Git         | Version control                            |
| GitHub      | Project hosting                            |

---

## 📁 Project Structure

```
Port-scanner/
├── main.py            # Entry point — CLI commands
├── scanner.py         # Port scanning engine
├── display.py         # Terminal output and tables
├── requirements.txt   # Python dependencies
└── screenshots/       # Terminal screenshots
    ├── 01_localhost_scan.png
    ├── 02_ports_scan.png
    ├── 03_nmap_scan.png
    └── 04_closed_ports.png
```

---

## ⚙️ Installation & Setup

```bash
# Clone repository
git clone https://github.com/nursezimtoikulova-sketch/Port-scanner.git
cd Port-scanner

# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install rich click

# Run the scanner
venv/bin/python main.py --help
```

---

## 🚀 Usage

```bash
# Scan top common ports
venv/bin/python main.py 127.0.0.1 --top

# Scan specific ports
venv/bin/python main.py 127.0.0.1 -p 22,80,443

# Scan port range
venv/bin/python main.py 127.0.0.1 -p 1-1024

# Scan real target
venv/bin/python main.py scanme.nmap.org --top

# Show closed ports too
venv/bin/python main.py 127.0.0.1 --top --show-closed

# Custom timeout and threads
venv/bin/python main.py 127.0.0.1 -p 1-1024 -t 0.5 -T 200
```

---

## 🔬 Test 1 — Localhost Scan (Top Ports)

**Command:** `venv/bin/python main.py 127.0.0.1 --top`

### 📸 Screenshot

![Localhost Scan](./screenshots/01_localhost_scan.png)

| Field         | Details                        |
|---------------|--------------------------------|
| 🎯 Target     | 127.0.0.1 (localhost)          |
| 📊 Ports      | 17 top common ports            |
| ✅ Open Ports | 0 (clean localhost)            |
| ⏱️ Speed      | Less than 1 second             |
| 🔧 Threads    | 100 parallel threads           |

---

## 🔬 Test 2 — Specific Ports Scan

**Command:** `venv/bin/python main.py 127.0.0.1 -p 22,80,443,3306,5432`

### 📸 Screenshot

![Ports Scan](./screenshots/02_ports_scan.png)

| Port | Service    | Status | Risk |
|------|------------|--------|------|
| 22   | SSH        | CLOSED | —    |
| 80   | HTTP       | CLOSED | —    |
| 443  | HTTPS      | CLOSED | —    |
| 3306 | MySQL      | CLOSED | —    |
| 5432 | PostgreSQL | CLOSED | —    |

---

## 🔬 Test 3 — Real Target Scan (scanme.nmap.org)

**Command:** `venv/bin/python main.py scanme.nmap.org --top`

### 📸 Screenshot

![Nmap Scan](./screenshots/03_nmap_scan.png)

### 🔍 Open Ports Found

| Port | Service | Status  | Banner                         |
|------|---------|---------|--------------------------------|
| 21   | FTP     | ✅ OPEN | —                              |
| 22   | SSH     | ✅ OPEN | SSH-2.0-OpenSSH_6.6.1p1 Ubuntu |
| 80   | HTTP    | ✅ OPEN | —                              |

### 🔍 Deep Analysis — Port 22 (SSH)

| Field          | Details                             |
|----------------|-------------------------------------|
| 🔢 Port        | 22                                  |
| 🔧 Service     | SSH (Secure Shell)                  |
| 📋 Banner      | SSH-2.0-OpenSSH_6.6.1p1            |
| 🖥️ OS Info     | Ubuntu Linux                        |
| ⚠️ Risk        | Old OpenSSH version — possible CVEs |
| 💡 Recommended | Update to latest OpenSSH version    |

### 🔍 Deep Analysis — Port 21 (FTP)

| Field          | Details                                   |
|----------------|-------------------------------------------|
| 🔢 Port        | 21                                        |
| 🔧 Service     | FTP (File Transfer Protocol)              |
| ⚠️ Risk        | FTP is unencrypted — plaintext credentials|
| 💡 Recommended | Use SFTP (port 22) instead of FTP         |

---

## 🔬 Test 4 — Show Closed Ports

**Command:** `venv/bin/python main.py 127.0.0.1 --top --show-closed`

### 📸 Screenshot

![Closed Ports](./screenshots/04_closed_ports.png)

---

## 🔑 Key Findings

### Finding 1 — scanme.nmap.org Has 3 Open Ports
- **Port 21 (FTP)** — unencrypted file transfer ⚠️
- **Port 22 (SSH)** — old OpenSSH 6.6.1 version ⚠️
- **Port 80 (HTTP)** — unencrypted web server ⚠️

### Finding 2 — Banner Grabbing Works
- SSH banner reveals: `OpenSSH_6.6.1p1 Ubuntu-2ubuntu2.13`
- This tells us the **exact software version** running
- Attackers use this to find **known CVE vulnerabilities**

### Finding 3 — Localhost is Clean
- All ports on `127.0.0.1` are **CLOSED**
- No unnecessary services running locally
- **Minimal attack surface** — good security posture

### Finding 4 — Multi-threading is Fast
- 17 ports scanned in **less than 1 second**
- 100 threads scan ports **in parallel**
- Much faster than sequential scanning

---

## ⚠️ Security Observations

| # | Finding               | Risk      | Recommendation                  |
|---|-----------------------|-----------|---------------------------------|
| 1 | FTP open (port 21)    | HIGH ⚠️   | Replace FTP with SFTP           |
| 2 | Old OpenSSH version   | MEDIUM ⚠️ | Update to latest OpenSSH        |
| 3 | HTTP open (port 80)   | MEDIUM ⚠️ | Redirect HTTP to HTTPS          |
| 4 | Localhost ports clean | SAFE ✅   | No unnecessary services running |

---

## 📋 Commands Reference Card

```bash
# Top common ports
venv/bin/python main.py <target> --top

# Specific ports
venv/bin/python main.py <target> -p 22,80,443

# Port range
venv/bin/python main.py <target> -p 1-1024

# Show closed ports
venv/bin/python main.py <target> --top --show-closed

# Fast scan
venv/bin/python main.py <target> -p 1-1024 -t 0.5 -T 200

# Slow accurate scan
venv/bin/python main.py <target> -p 1-1024 -t 2.0 -T 50
```

---

## 📚 What I Learned

- How **TCP port scanning** works at socket level
- What **open vs closed ports** mean for security
- How **banner grabbing** reveals service versions
- How **multi-threading** makes scanning faster
- How to identify **risky services** (FTP, old SSH)
- How attackers use **open ports** to find vulnerabilities
- How to build a **CLI security tool** from scratch
- Understanding **network reconnaissance** methodology

---

*Nursezim Toikulova — Port Scanner CLI Project*
