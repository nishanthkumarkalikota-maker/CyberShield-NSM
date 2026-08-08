import os


class Config:

    # ==========================================
    # Flask
    # ==========================================

    SECRET_KEY = os.environ.get(
        "SECRET_KEY",
        "nsm-development-key"
    )

    DEBUG = True


    # ==========================================
    # Database
    # ==========================================

    DATABASE_PATH = os.environ.get(
        "NSM_DATABASE",
        "database/alerts.db"
    )


    # ==========================================
    # Monitoring
    # ==========================================

    MONITOR_INTERVAL = 5


    # ==========================================
    # Threat Intelligence
    # ==========================================

    ABUSEIPDB_API_KEY = os.environ.get(
        "ABUSEIPDB_API_KEY",
        ""
    )

    ABUSEIPDB_URL = (
        "https://api.abuseipdb.com/api/v2/check"
    )