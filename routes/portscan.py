from flask import Blueprint, render_template

from modules.portscan_detector import get_portscan_attacks


portscan_bp = Blueprint("portscan", __name__)


@portscan_bp.route("/portscan")
def portscan():

    attacks = get_portscan_attacks()

    return render_template(
        "portscan.html",
        attacks=attacks
    )