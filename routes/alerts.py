from flask import Blueprint, render_template

from database.database import get_all_alerts


alerts_bp = Blueprint("alerts", __name__)


@alerts_bp.route("/alerts")
def alerts():

    all_alerts = get_all_alerts()

    return render_template(
        "alerts.html",
        alerts=all_alerts
    )