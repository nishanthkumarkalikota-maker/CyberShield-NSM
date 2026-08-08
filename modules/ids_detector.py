def get_ids_alerts():

    alerts = [
        {
            "rule": "Possible SSH Brute Force",
            "source": "192.168.1.10",
            "severity": "Critical"
        },
        {
            "rule": "Port Scan Detected",
            "source": "192.168.1.20",
            "severity": "Warning"
        },
        {
            "rule": "SQL Injection Attempt",
            "source": "192.168.1.30",
            "severity": "Critical"
        }
    ]

    return alerts