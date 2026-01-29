import time
from datetime import datetime, timedelta
from collections import defaultdict

LOG_FILE = "/logs/auth.log"
CHECK_INTERVAL = 2  # seconds

FAILED_THRESHOLD = 10
TIME_WINDOW = timedelta(minutes=2)

# Store failed attempts per IP
failed_attempts = defaultdict(list)

# Track which IPs already alerted
alerted_ips = set()

def parse_log_line(line):
    """
    Extract timestamp and IP from an auth.log failed SSH line.
    """
    try:
        parts = line.split()
        timestamp_str = " ".join(parts[0:3])
        timestamp = datetime.strptime(timestamp_str, "%b %d %H:%M:%S")

        ip_index = parts.index("from") + 1
        ip = parts[ip_index]

        return timestamp, ip
    except Exception:
        return None, None

def analyze_logs():
    print("[*] Analyzer started. Monitoring logs...")
    last_position = 0

    while True:
        try:
            with open(LOG_FILE, "r") as log_file:
                log_file.seek(last_position)
                lines = log_file.readlines()
                last_position = log_file.tell()

                for line in lines:
                    if "Failed password" not in line:
                        continue

                    timestamp, ip = parse_log_line(line)
                    if not timestamp or not ip:
                        continue

                    failed_attempts[ip].append(timestamp)
                    cleanup_old_attempts(ip)

                    if should_alert(ip):
                        raise_alert(ip)

        except FileNotFoundError:
            # Log file not created yet
            pass

        time.sleep(CHECK_INTERVAL)

def cleanup_old_attempts(ip):
    """
    Remove attempts outside the time window.
    """
    cutoff = datetime.now() - TIME_WINDOW
    failed_attempts[ip] = [
        t for t in failed_attempts[ip] if t >= cutoff
    ]

def should_alert(ip):
    """
    Check if IP crosses brute-force threshold.
    """
    return (
        len(failed_attempts[ip]) >= FAILED_THRESHOLD
        and ip not in alerted_ips
    )

def raise_alert(ip):
    """
    Raise SOC-style alert.
    """
    alerted_ips.add(ip)
    print("\n[ALERT] SSH Brute Force Detected")
    print(f"IP Address: {ip}")
    print(f"Attempts: {len(failed_attempts[ip])}")
    print(f"Time Window: {TIME_WINDOW}\n")

if __name__ == "__main__":
    analyze_logs()
