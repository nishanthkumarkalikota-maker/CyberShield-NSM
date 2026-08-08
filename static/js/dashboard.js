async function refreshDashboard() {

    const response = await fetch("/api/dashboard");
    const data = await response.json();

    // Update statistics
    document.getElementById("total").innerText = data.total;
    document.getElementById("critical").innerText = data.critical;
    document.getElementById("warning").innerText = data.warning;
    document.getElementById("normal").innerText = data.normal;

    // Update alerts table
    const table = document.getElementById("alertsTable");

    if (table) {

        table.innerHTML = "";

        data.alerts.forEach(alert => {

            let badge = "";

            if (alert.severity === "Critical") {

                badge = '<span class="badge bg-danger">Critical</span>';

            }
            else if (alert.severity === "Warning") {

                badge = '<span class="badge bg-warning text-dark">Warning</span>';

            }
            else {

                badge = '<span class="badge bg-success">Normal</span>';

            }

            table.innerHTML += `
                <tr>
                    <td>${alert.module}</td>
                    <td>${alert.ip}</td>
                    <td>${alert.attack}</td>
                    <td>${badge}</td>
                    <td>${alert.abuse_score}</td>
                    <td>${alert.country}</td>
                    <td>${alert.isp}</td>
                    <td>${alert.reports}</td>
                </tr>
            `;
        });

    }

}

refreshDashboard();

// Refresh every 5 seconds
setInterval(refreshDashboard, 5000);