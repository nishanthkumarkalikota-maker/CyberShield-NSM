import re
from collections import defaultdict

LOG_FILE = "logs/ssh_logs.txt"


def get_ssh_attacks():

    attack_count = defaultdict(int)

    try:

        with open(LOG_FILE, "r", encoding="utf-8") as file:

            for line in file:

                line = line.strip()

                if not line:
                    continue

                if "Failed password" not in line:
                    continue

                match = re.search(r'from (\d+\.\d+\.\d+\.\d+)', line)

                if match:

                    ip = match.group(1)

                    attack_count[ip] += 1

    except FileNotFoundError:

        print("SSH log file not found.")

        return []

    attacks = []

    for ip, attempts in attack_count.items():

        if attempts >= 10:
            severity = "Critical"

        elif attempts >= 5:
            severity = "Warning"

        else:
            severity = "Normal"

        attacks.append({

            "ip": ip,

            "attack_type": "SSH Brute Force",

            "attempts": attempts,

            "status": severity

        })

    return attacks