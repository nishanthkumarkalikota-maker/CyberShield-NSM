from flask import Flask

# ==========================================
# Configuration
# ==========================================

from config import Config


# ==========================================
# Database
# ==========================================

from database.database import create_database


# ==========================================
# Background Monitor
# ==========================================

from services.monitor import start_monitor


# ==========================================
# Blueprints
# ==========================================

from routes.dashboard import dashboard_bp
from routes.api import api_bp
from routes.ssh import ssh_bp
from routes.portscan import portscan_bp
from routes.webattack import webattack_bp
from routes.malware import malware_bp
from routes.ids import ids_bp
from routes.alerts import alerts_bp


# ==========================================
# Flask Application
# ==========================================

app = Flask(__name__)

app.config.from_object(Config)


# ==========================================
# Register Blueprints
# ==========================================

app.register_blueprint(dashboard_bp)

app.register_blueprint(api_bp)

app.register_blueprint(ssh_bp)

app.register_blueprint(portscan_bp)

app.register_blueprint(webattack_bp)

app.register_blueprint(malware_bp)

app.register_blueprint(ids_bp)

app.register_blueprint(alerts_bp)


# ==========================================
# Main
# ==========================================

if __name__ == "__main__":

    create_database()

    start_monitor()

    app.run(
        debug=app.config["DEBUG"],
        use_reloader=False
    )