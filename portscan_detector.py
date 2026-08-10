from scapy.all import sniff, IP, TCP
from collections import defaultdict

# Dictionary to store ports accessed by each IP
port_access = defaultdict(set)

# Threshold for port scan detection
THRESHOLD = 2


def detect_port_scan(packet):

    if packet.haslayer(IP) and packet.haslayer(TCP):

        src_ip = packet[IP].src
        dst_port = packet[TCP].dport

        port_access[src_ip].add(dst_port)

        print(f"{src_ip} -> Port {dst_port}")

        # Check if threshold reached
        if len(port_access[src_ip]) >= THRESHOLD:

            print("\n" + "="*50)

            print("[ALERT] PORT SCAN DETECTED!")

            print(f"Attacker IP : {src_ip}")

            print("Ports Accessed :")

            print(sorted(port_access[src_ip]))

            print("="*50)


print("[INFO] Port Scan Detection Started...")
print("[INFO] Press CTRL + C to stop.\n")

sniff(prn=detect_port_scan, store=False)
