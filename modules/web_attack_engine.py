import re

SQL_PATTERNS = [
    r"union\s+select",
    r"or\s+1=1",
    r"drop\s+table",
    r"insert\s+into",
    r"delete\s+from",
    r"information_schema",
    r"sleep\s*\(",
    r"benchmark\s*\("
]

XSS_PATTERNS = [
    r"<script",
    r"javascript:",
    r"onerror=",
    r"onload=",
    r"alert\s*\(",
    r"<img",
    r"<svg"
]

DIRECTORY_PATTERNS = [
    r"\.\./",
    r"\.\.\\",
    r"/etc/passwd",
    r"boot.ini",
    r"windows/system32"
]

COMMAND_PATTERNS = [
    r"&&",
    r"\|\|",
    r";",
    r"cmd.exe",
    r"powershell",
    r"/bin/sh",
    r"whoami",
    r"net user"
]


def detect_web_attack(payload):

    payload = payload.lower()

    for pattern in SQL_PATTERNS:
        if re.search(pattern, payload):
            return "SQL Injection"

    for pattern in XSS_PATTERNS:
        if re.search(pattern, payload):
            return "Cross Site Scripting"

    for pattern in DIRECTORY_PATTERNS:
        if re.search(pattern, payload):
            return "Directory Traversal"

    for pattern in COMMAND_PATTERNS:
        if re.search(pattern, payload):
            return "Command Injection"

    return None
