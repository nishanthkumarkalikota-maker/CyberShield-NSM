from flask import Blueprint, jsonify

from database.database import (
    get_all_alerts,
    get_attack_timeline
)


# ==========================================
# API Blueprint
# ==========================================

api_bp = Blueprint(
    "api",
    __name__
)


# ==========================================
# Dashboard API
# ==========================================

@api_bp.route("/api/dashboard")
def dashboard_api():

    alerts = get_all_alerts()

    total_alerts = len(alerts)

    critical = sum(
        1
        for alert in alerts
        if alert[3] == "Critical"
    )

    warning = sum(
        1
        for alert in alerts
        if alert[3] == "Warning"
    )

    normal = sum(
        1
        for alert in alerts
        if alert[3] == "Normal"
    )

    return jsonify({

        "total": total_alerts,

        "critical": critical,

        "warning": warning,

        "normal": normal,

        "timeline": get_attack_timeline(),

        "alerts": [

            {
                "module": alert[0],
                "ip": alert[1],
                "attack": alert[2],
                "severity": alert[3],
                "abuse_score": alert[4],
                "country": alert[5],
                "isp": alert[6],
                "reports": alert[7]
            }

            for alert in alerts

        ]

    })