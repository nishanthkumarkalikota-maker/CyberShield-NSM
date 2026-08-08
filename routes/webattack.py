from flask import Blueprint, render_template, request

from modules.web_detector import get_web_attacks
from services.web_service import process_web_request


webattack_bp = Blueprint("webattack", __name__)


# ==========================================
# Web Attack Detection
# ==========================================

@webattack_bp.route("/webattacks")
def webattacks():

    attacks = get_web_attacks()

    return render_template(
        "webattacks.html",
        attacks=attacks
    )


# ==========================================
# Web Attack Tester
# ==========================================

@webattack_bp.route("/webtester", methods=["GET", "POST"])
def webtester():

    result = None

    if request.method == "POST":

        ip = request.form.get("ip", "").strip()
        payload = request.form.get("payload", "").strip()

        if ip and payload:

            process_web_request(ip, payload)

            result = (
                "Payload analyzed successfully. "
                "Check the dashboard."
            )

        else:

            result = "Please enter both IP address and payload."

    return render_template(
        "web_test.html",
        result=result
    )