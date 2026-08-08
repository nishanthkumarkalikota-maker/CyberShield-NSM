from scapy.all import sniff

print("Listening for packets... Press Ctrl+C to stop.")

def packet_callback(packet):
    print(packet.summary())

sniff(prn=packet_callback, store=False, count=10)