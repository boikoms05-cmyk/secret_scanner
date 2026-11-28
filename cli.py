import argparse
from scanner.git_walker import scan_repository

def main():
    parser = argparse.ArgumentParser(description="Git Repository Leak Scanner")
    parser.add_argument("path", help="Path to the local Git repository")
    args = parser.parse_args()

    findings = scan_repository(args.path)
    if not findings:
        print("No secrets found! The repository is clean.")
    else:
        print(f"Possible leaks found: {len(findings)}\n")
        for finding in findings:
            print(f"[{finding.rule_name}] {finding.file_path}:{finding.line_number} (commit {finding.commit_hash})")
            print(f"  Secret: {finding.secret}\n")

if __name__ == "__main__":
    main()