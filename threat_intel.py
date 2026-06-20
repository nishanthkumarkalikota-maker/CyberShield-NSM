import requests


def check_ip(ip):

    url = f"https://ipinfo.io/{ip}/json"

    response = requests.get(url)

    data = response.json()

    print("\n" + "=" * 50)

    print("Threat Intelligence Report")

    print("=" * 50)

    print("IP Address :", ip)

    print("City       :", data.get("city"))

    print("Region     :", data.get("region"))

    print("Country    :", data.get("country"))

    print("Organization :", data.get("org"))

    print("=" * 50)


# Test

check_ip("8.8.8.8")
