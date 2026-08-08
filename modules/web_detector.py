def get_web_attacks():

    attacks = [
        {
            "ip": "192.168.1.101",
            "attack": "SQL Injection",
            "severity": "Critical"
        },
        {
            "ip": "192.168.1.102",
            "attack": "Cross Site Scripting (XSS)",
            "severity": "Warning"
        },
        {
            "ip": "192.168.1.103",
            "attack": "Directory Traversal",
            "severity": "Critical"
        }
    ]

    return attacks