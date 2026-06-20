from flask import Flask, render_template
import sqlite3

app = Flask(__name__)

@app.route("/")
def home():

    conn = sqlite3.connect("cybershield.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM alerts")

    alerts = cursor.fetchall()

    total_alerts = len(alerts)

    port_scans = 0
    ssh_attacks = 0

    for alert in alerts:

        if alert[3] == "Port Scan":
            port_scans += 1

        elif alert[3] == "SSH BF":
            ssh_attacks += 1

    conn.close()

    return render_template(
        "index.html",
        alerts=alerts,
        total_alerts=total_alerts,
        port_scans=port_scans,
        ssh_attacks=ssh_attacks
    )


if __name__ == "__main__":
    app.run(debug=True)
