from git import Repo
from scanner.detector import scan_line
from scanner.models import Finding


def scan_repository(repo_path: str) -> list[Finding]:
    repo = Repo(repo_path)
    findings = []
    seen_blobs = set()

    for commit in repo.iter_commits("--all"):
        commit_hash = commit.hexsha[:7]

        for item in commit.tree.traverse():
            if item.type != "blob":
                continue
            if item.hexsha in seen_blobs:
                continue
            else:
                seen_blobs.add(item.hexsha)

            raw_data = item.data_stream.read()
            if b"\x00" in raw_data:
                continue

            content = raw_data.decode("utf-8", errors="ignore")

            for line_number, line in enumerate(content.splitlines(), start=1):
                line_findings = scan_line(line, file_path=item.path, line_number=line_number, commit_hash=commit_hash)
                findings.extend(line_findings)

    return findings