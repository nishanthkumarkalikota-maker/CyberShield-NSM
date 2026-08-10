from scapy.all import sniff, IP, TCP, UDP, ICMP


def process_packet(packet):
    print("\n" + "="*50)

    # Check if packet has IP layer
    if packet.haslayer(IP):

        src_ip = packet[IP].src
        dst_ip = packet[IP].dst

        print(f"Source IP      : {src_ip}")
        print(f"Destination IP : {dst_ip}")

        # TCP
        if packet.haslayer(TCP):

            print("Protocol       : TCP")
            print(f"Source Port    : {packet[TCP].sport}")
            print(f"Destination Port : {packet[TCP].dport}")

        # UDP
        elif packet.haslayer(UDP):

            print("Protocol       : UDP")
            print(f"Source Port    : {packet[UDP].sport}")
            print(f"Destination Port : {packet[UDP].dport}")

        # ICMP
        elif packet.haslayer(ICMP):

            print("Protocol       : ICMP")

        else:

            print("Protocol       : Other")

    print("="*50)


print("[INFO] Packet Capture Started...")
print("[INFO] Press CTRL + C to stop.\n")

sniff(prn=process_packet, store=False)
