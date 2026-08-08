import requests

API_KEY = "12ace1978840d3fbd0d9cd569d6ff5157fbf4c9b326229842e0190abf29ea72923f6da0a1b5334bd"

URL = "https://api.abuseipdb.com/api/v2/check"


def check_ip(ip):

    headers = {
        "Key": API_KEY,
        "Accept": "application/json"
    }

    params = {
        "ipAddress": ip,
        "maxAgeInDays": 90
    }

    try:

        response = requests.get(
            URL,
            headers=headers,
            params=params,
            timeout=10
        )

        if response.status_code != 200:
            print("Status Code:", response.status_code)
            print("Response:", response.text)
            return None

        data = response.json()["data"]

        return {
            "abuse_score": data["abuseConfidenceScore"],
            "country": data["countryCode"],
            "isp": data["isp"],
            "reports": data["totalReports"]
        }

    except Exception as e:
        print("Threat Intelligence Error:", e)
        return None