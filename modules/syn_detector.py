import time

from services.alert_service import create_alert

syn_tracker = {}

TIME_WINDOW = 5      # seconds
SYN_THRESHOLD = 50   # SYN packets


def detect_syn_flood(src_ip):

    current_time = time.time()

    if src_ip not in syn_tracker:
        syn_tracker[src_ip] = []

    syn_tracker[src_ip].append(current_time)

    # Keep only recent SYN packets
    syn_tracker[src_ip] = [

        t

        for t in syn_tracker[src_ip]

        if current_time - t <= TIME_WINDOW

    ]

    # Trigger alert if threshold is exceeded
    if len(syn_tracker[src_ip]) >= SYN_THRESHOLD:

        create_alert(
            "Network",
            src_ip,
            "SYN Flood Attack Detected",
            "Critical"
        )

        # Clear tracker to avoid duplicate alerts
        syn_tracker[src_ip].clear()