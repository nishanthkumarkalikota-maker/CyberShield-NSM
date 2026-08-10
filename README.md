# CyberShield: AI-Powered Network Security Monitoring and Intrusion Detection System

## Overview

CyberShield is a cybersecurity project developed using Python, Flask, Scapy, and SQLite. It is designed to monitor network traffic, detect suspicious activities, and provide a web-based dashboard for security analysis.

The system captures live packets, detects Port Scan attacks and SSH Brute Force attacks, stores alerts in a SQLite database, and visualizes them using a Flask dashboard.

---

## Features

* Live Packet Capture using Scapy
* Port Scan Detection
* SSH Brute Force Detection
* SQLite Alert Database
* Command Line Alert System
* Flask Web Dashboard
* Dashboard Statistics
* Attack Distribution Graphs
* Threat Intelligence Module

---

## Technologies Used

* Python
* Flask
* Scapy
* SQLite
* HTML
* CSS
* Chart.js

---

## Project Structure

```text
CyberShield/

├── app.py
├── main.py

├── packet_capture.py
├── portscan_detector.py
├── ssh_detector.py

├── database.py
├── alerts.py

├── threat_intel.py
├── ai_classifier.py

├── cybershield.db

├── templates/
│   └── index.html

├── static/
│   └── style.css

├── reports/

├── README.md

└── requirements.txt
```

## Modules

### Packet Capture Module

Captures live network packets using Scapy and extracts important details such as source IP, destination IP, ports, and protocols.

### Port Scan Detection

Detects suspicious port scanning behavior by monitoring connections to multiple ports within a short time interval.

### SSH Brute Force Detection

Detects repeated SSH login attempts from the same IP address and generates alerts.

### Threat Intelligence

Provides IP information such as location, organization, and network details.

### Dashboard

Displays alerts, statistics, and attack distribution graphs through a Flask web interface.

---

## Future Enhancements

* VirusTotal API Integration
* AI-based Threat Classification
* Real-time Dashboard Updates
* Automated IP Blocking

---

## Author

**Kalikota Nishanth Kumar**

B.Tech CSE (Cybersecurity)

CyberShield Internship Project
