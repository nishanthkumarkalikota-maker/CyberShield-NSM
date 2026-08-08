from services.web_service import process_web_request

process_web_request(
    "8.8.8.8",
    "id=1 UNION SELECT username,password FROM users"
)

process_web_request(
    "1.1.1.1",
    "<script>alert('XSS')</script>"
)

process_web_request(
    "192.168.1.10",
    "username=admin"
)