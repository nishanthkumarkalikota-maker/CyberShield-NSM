def get_portscan_attacks():

    attacks = [
        {
            "ip": "192.168.1.50",
            "ports": 35,
            "status": "Critical"
        },
        {
            "ip": "192.168.1.22",
            "ports": 18,
            "status": "Warning"
        },
        {
            "ip": "10.0.0.8",
            "ports": 4,
            "status": "Normal"
        }
    ]

    return attacks