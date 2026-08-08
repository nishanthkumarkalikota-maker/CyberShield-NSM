from flask import Blueprint, render_template

from modules.ssh_detector import get_ssh_attacks


ssh_bp = Blueprint("ssh", __name__)


@ssh_bp.route("/ssh")
def ssh():

    attacks = get_ssh_attacks()

    return render_template(
        "ssh.html",
        attacks=attacks
    )