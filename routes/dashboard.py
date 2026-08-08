from flask import Blueprint, render_template

from database.database import (
    get_all_alerts,
    get_top_attackers
)


dashboard_bp = Blueprint(
    "dashboard",
    __name__
)


@dashboard_bp.route("/")
def dashboard():

    alerts = get_all_alerts()

    top_attackers = get_top_attackers()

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

    return render_template(
        "index.html",
        total_alerts=total_alerts,
        critical=critical,
        warning=warning,
        normal=normal,
        recent_alerts=alerts,
        top_attackers=top_attackers
    )