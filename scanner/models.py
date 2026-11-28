from dataclasses import dataclass

@dataclass
class Finding:
    rule_name: str
    secret: str
    file_path: str = ""
    line_number: int = 0
    commit_hash: str = ""
