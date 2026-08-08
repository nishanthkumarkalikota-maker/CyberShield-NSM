import sqlite3

DATABASE = "database/alerts.db"


# ==========================================
# Create Database
# ==========================================

def create_database():

    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS alerts(

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        module TEXT,

        ip TEXT,

        attack TEXT,

        severity TEXT,

        abuse_score INTEGER,

        country TEXT,

        isp TEXT,

        reports INTEGER

    )
    """)

    conn.commit()
    conn.close()


# ==========================================
# Check Duplicate Alerts
# ==========================================

def alert_exists(module, ip, attack):

    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT COUNT(*)
        FROM alerts
        WHERE module=? AND ip=? AND attack=?
        """,
        (module, ip, attack)
    )

    exists = cursor.fetchone()[0]

    conn.close()

    return exists > 0


# ==========================================
# Insert Alert
# ==========================================

def insert_alert(
    module,
    ip,
    attack,
    severity,
    abuse_score=0,
    country="Unknown",
    isp="Unknown",
    reports=0
):

    if alert_exists(module, ip, attack):
        return

    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO alerts(
            module,
            ip,
            attack,
            severity,
            abuse_score,
            country,
            isp,
            reports
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
        """,
        (
            module,
            ip,
            attack,
            severity,
            abuse_score,
            country,
            isp,
            reports
        )
    )

    conn.commit()
    conn.close()


# ==========================================
# Get All Alerts
# ==========================================

def get_all_alerts():

    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            module,
            ip,
            attack,
            severity,
            abuse_score,
            country,
            isp,
            reports
        FROM alerts
        ORDER BY id DESC
    """)

    alerts = cursor.fetchall()

    conn.close()

    return alerts
def get_top_attackers():

    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT ip, COUNT(*) AS total
        FROM alerts
        GROUP BY ip
        ORDER BY total DESC
        LIMIT 5
    """)

    attackers = cursor.fetchall()

    conn.close()

    return attackers
def get_attack_timeline():

    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    cursor.execute("""
        SELECT DATE('now') AS day, COUNT(*)
        FROM alerts
        GROUP BY day
    """)

    timeline = cursor.fetchall()

    conn.close()

    return timeline