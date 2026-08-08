import threading
import time

from services.ssh_service import process_ssh_logs
from services.packet_capture import start_packet_capture


def monitor_ssh():

    while True:

        try:
            process_ssh_logs()

        except Exception as e:
            print("SSH Monitor Error:", e)

        time.sleep(5)


def monitor_packets():

    try:
        start_packet_capture()

    except Exception as e:
        print("Packet Capture Error:", e)


def start_monitor():

    ssh_thread = threading.Thread(
        target=monitor_ssh,
        daemon=True
    )

    packet_thread = threading.Thread(
        target=monitor_packets,
        daemon=True
    )

    ssh_thread.start()
    packet_thread.start()