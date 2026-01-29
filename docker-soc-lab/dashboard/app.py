import time

def start_dashboard():
    print("[*] SOC Dashboard started")
    print("[*] Waiting for alerts...\n")

    while True:
        # In v1, alerts are shown via analyzer container logs
        # This dashboard acts as a placeholder for future alert ingestion
        time.sleep(5)

if __name__ == "__main__":
    start_dashboard()
