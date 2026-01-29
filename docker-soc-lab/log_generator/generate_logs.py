import time
import random
from datetime import datetime

LOG_FILE = "/logs/auth.log"

IPS = [
    "192.168.1.23",
    "10.0.0.45",
    "172.16.0.12",
    "203.0.113.5"
]

USERS = ["root", "admin", "test", "ubuntu", "guest"]

def generate_failed_ssh_log():
    timestamp = datetime.now().strftime("%b %d %H:%M:%S")
    ip = random.choice(IPS)
    user = random.choice(USERS)
    port = random.randint(40000, 60000)

    log_line = (
        f"{timestamp} server sshd[1024]: "
        f"Failed password for invalid user {user} "
        f"from {ip} port {port} ssh2\n"
    )
    return log_line

def write_logs():
    while True:
        with open(LOG_FILE, "a") as log_file:
            burst = random.choice([1, 3, 5, 10])
            for _ in range(burst):
                log_file.write(generate_failed_ssh_log())

        time.sleep(random.randint(1, 3))

if __name__ == "__main__":
    print("[*] Log generator started. Writing auth logs...")
    write_logs()
