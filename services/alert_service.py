from database.database import insert_alert
from threat_intel.abuseipdb import check_ip


def create_alert(module, ip, attack, severity):
    """
    Creates an alert and enriches it with
    Threat Intelligence from AbuseIPDB.
    """

    # Default Threat Intelligence values
    abuse_score = 0
    country = "Unknown"
    isp = "Unknown"
    reports = 0

    # Check IP Reputation
    reputation = check_ip(ip)

    if reputation:

        abuse_score = reputation.get("abuse_score", 0)
        country = reputation.get("country", "Unknown")
        isp = reputation.get("isp", "Unknown")
        reports = reputation.get("reports", 0)

        print("\n========== Threat Intelligence ==========")
        print(f"Module      : {module}")
        print(f"IP Address  : {ip}")
        print(f"Attack      : {attack}")
        print(f"Severity    : {severity}")
        print(f"Abuse Score : {abuse_score}")
        print(f"Country     : {country}")
        print(f"ISP         : {isp}")
        print(f"Reports     : {reports}")
        print("=========================================\n")

    # Save alert to database
    insert_alert(
        module,
        ip,
        attack,
        severity,
        abuse_score,
        country,
        isp,
        reports
    )