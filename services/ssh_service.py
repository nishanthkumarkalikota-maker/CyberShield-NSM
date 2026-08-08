from modules.ssh_detector import get_ssh_attacks
from services.alert_service import create_alert


def process_ssh_logs():
    """
    Reads parsed SSH attacks and stores them in the database.
    """

    attacks = get_ssh_attacks()

    for attack in attacks:

        create_alert(
            "SSH",
            attack["ip"],
            f"{attack['attack_type']} ({attack['attempts']} Attempts)",
            attack["status"]
        )