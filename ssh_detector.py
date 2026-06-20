from collections import defaultdict

# Dictionary to count login attempts
failed_attempts = defaultdict(int)

# Threshold
THRESHOLD = 5


def detect_ssh_attack(ip):

    failed_attempts[ip] += 1

    print(f"Failed login from {ip}")

    if failed_attempts[ip] >= THRESHOLD:

        print("\n" + "=" * 50)

        print("[ALERT] SSH BRUTE FORCE DETECTED!")

        print(f"Attacker IP : {ip}")

        print(f"Attempts : {failed_attempts[ip]}")

        print("=" * 50)


# Test

for i in range(6):

    detect_ssh_attack("192.168.1.100")
