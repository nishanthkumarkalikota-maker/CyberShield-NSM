import time

from services.alert_service import create_alert

connections = {}

TIME_WINDOW = 10
PORT_THRESHOLD = 10


def detect_port_scan(src_ip, dst_port):

    current_time = time.time()

    if src_ip not in connections:
        connections[src_ip] = []

    connections[src_ip].append((current_time, dst_port))

    # Keep only recent connections
    connections[src_ip] = [

        entry

        for entry in connections[src_ip]

        if current_time - entry[0] <= TIME_WINDOW

    ]

    unique_ports = {

        port

        for _, port in connections[src_ip]

    }

    if len(unique_ports) >= PORT_THRESHOLD:

        create_alert(
            "Network",
            src_ip,
            "Real-Time Port Scan Detected",
            "Critical"
        )

        # Reset tracker after alert
        connections[src_ip].clear()