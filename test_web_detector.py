from modules.web_attack_engine import detect_web_attack

payloads = [

    "id=1 UNION SELECT username,password FROM users",

    "<script>alert('x')</script>",

    "../../etc/passwd",

    "ping 127.0.0.1 && whoami",

    "username=admin"

]

for payload in payloads:

    print("=" * 50)
    print("Payload :", payload)
    print("Detection :", detect_web_attack(payload))