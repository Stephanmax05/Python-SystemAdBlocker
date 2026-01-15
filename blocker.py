import time
import logging
from datetime import datetime as dt

# 1. Setup Logging - This creates a file called 'blocker_log.txt'
logging.basicConfig(
    filename='blocker_log.txt',
    level=logging.INFO,
    format='%(asctime)s - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S'
)

hosts_path = r"C:\Windows\System32\drivers\etc\hosts"
redirect = "127.0.0.1"

# Load websites
with open("websites.txt", "r") as f:
    websites_to_block = [line.strip() for line in f if line.strip()]

def start_blocking():
    try:
        with open(hosts_path, 'r+') as file:
            content = file.read()
            for website in websites_to_block:
                if website not in content:
                    file.write(f"{redirect} {website}\n")
                    # Log each blocked site
                    logging.info(f"BLOCKED: {website}")
        print("🛡️ Ad Blocker is active and logging...")
    except PermissionError:
        print("❌ ERROR: Run VS Code as Administrator!")
        logging.error("Failed to start: Missing Administrator permissions.")

if __name__ == "__main__":
    logging.info("--- Ad Blocker Session Started ---")
    start_blocking()
    try:
        while True:
            time.sleep(10)
    except KeyboardInterrupt:
        logging.info("--- Ad Blocker Session Ended by User ---")
        print("\n🛑 Blocker stopped.")