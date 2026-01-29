Dockerized SOC Lab: Log Analysis & Threat Detection

Overview
This project is a containerized Security Operations Center (SOC) mini-lab designed to simulate real-world log analysis and threat detection workflows. It focuses on detecting SSH brute-force attacks using Linux authentication logs and rule-based correlation logic.

The goal is to demonstrate practical SOC, Blue Team, and security engineering skills using lightweight, understandable components.

Problem Statement
In real-world environments, SOC teams must analyze large volumes of authentication logs to detect malicious behavior such as brute-force attacks. Manual log inspection is inefficient and error-prone.

This project simulates:
- A Linux server under attack
- Continuous log generation
- Automated detection of suspicious behavior
- SOC-style alerting

---
 Architecture
+------------------+ +----------------+ +------------------+
| Log Generator | -----> | Log Analyzer | -----> | SOC Dashboard |
| (Attack Sim) | Logs | (Detection) | Alerts | (Visibility) |
+------------------+ +----------------+ +------------------+

- Each component runs in an isolated Docker container
- Logs are shared via a Docker-managed volume
- Detection logic is separated from log generation

---

## Detection Logic

### SSH Brute-Force Detection
An alert is generated when:
- 10 or more failed SSH login attempts
- From the same IP address
- Within a 2-minute time window

The analyzer:
- Parses Linux `auth.log`-style entries
- Tracks failed attempts per IP
- Applies time-window correlation
- Raises a single alert per incident to reduce noise

Example alert:
[ALERT] SSH Brute Force Detected
IP Address: 192.168.1.23
Attempts: 15
Time Window: 0:02:00
Prerequisites
- Docker
- Docker Compose
