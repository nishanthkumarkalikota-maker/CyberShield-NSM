from flask import Blueprint, render_template

from modules.ids_detector import get_ids_alerts


ids_bp = Blueprint("ids", __name__)


@ids_bp.route("/ids")
def ids():

    alerts = get_ids_alerts()

    return render_template(
        "ids.html",
        alerts=alerts
    )