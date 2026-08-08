from scapy.all import sniff
from scapy.layers.inet import IP, TCP

from modules.realtime_portscan import detect_port_scan
from modules.syn_detector import detect_syn_flood


def process_packet(packet):

    if IP not in packet:
        return

    if TCP not in packet:
        return

    src_ip = packet[IP].src
    dst_port = packet[TCP].dport

    detect_port_scan(src_ip, dst_port)

    flags = packet[TCP].flags

    if flags == "S":
        detect_syn_flood(src_ip)


def start_packet_capture():

    print("[+] Packet Capture Started...")

    sniff(
        prn=process_packet,
        store=False
    )