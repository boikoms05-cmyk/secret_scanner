import re
from scanner.entropy import calculate_entropy
from scanner.rules import find_secrets_by_rules
from scanner.models import Finding

WORD_PATTERN = re.compile(r"[A-Za-z0-9+/=_-]{20,}")
ENTROPY_THRESHOLD = 4.5

def scan_line(
    line: str,
    file_path: str = "",
    line_number: int = 0,
    commit_hash: str = "",
) -> list[Finding]:
    findings = []
    seen_secrets = set()

    rule_matches = find_secrets_by_rules(line)
    for rule_name, secret in rule_matches:
        finding = Finding(rule_name=rule_name,
                secret=secret,
                file_path=file_path,
                line_number=line_number,
                commit_hash=commit_hash)
        findings.append(finding)
        seen_secrets.add(secret)

    for match in WORD_PATTERN.finditer(line):
        word = match.group()
        if word in seen_secrets:
            continue
        if calculate_entropy(word) >= ENTROPY_THRESHOLD:
            finding = Finding(rule_name="High Entropy String",
                                secret=word,
                                file_path=file_path,
                                line_number=line_number,
                                commit_hash=commit_hash)
            findings.append(finding)

    return findings
