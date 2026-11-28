import re

RULES = {
    "AWS Access key": re.compile(r"AKIA[0-9A-Z]{16}"),
    "GitHub Token": re.compile(r"ghp_[a-zA-Z0-9]{36}"),
    "Private Key": re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"),
    "Telegram Bot": re.compile(r"\d{8,10}:[a-zA-Z0-9_-]{35}")
}

def find_secrets_by_rules(text: str) -> list[tuple[str, str]]:
    findings = []
    for rule_name, pattern in RULES.items():
        for match in re.finditer(pattern, text):
            findings.append((rule_name, match.group()))

    return findings
