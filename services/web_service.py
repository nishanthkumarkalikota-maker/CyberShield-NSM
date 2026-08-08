from modules.web_attack_engine import detect_web_attack
from services.alert_service import create_alert


def process_web_request(ip, payload):
    """
    Analyze an HTTP request payload for attacks.
    """

    attack = detect_web_attack(payload)

    if attack:

        create_alert(
            "Web",
            ip,
            attack,
            "Critical"
        )

        print(f"[WEB] Attack Detected: {attack} ({ip})")

    else:

        print("[WEB] No attack detected.")