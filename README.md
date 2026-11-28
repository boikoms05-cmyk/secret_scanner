# Git Secret Scanner

A lightweight CLI tool written in Python for detecting accidentally committed secrets (API keys, tokens, private keys, and high-entropy strings) across the **entire Git commit history** of a local repository.

Built to explore how real-world AppSec / DevSecOps tools like **Gitleaks** and **TruffleHog** work under the hood.

---

## Features

- **Full Git History Scanning:** Traverses Git objects (`Commit → Tree → Blob`) across all branches to catch secrets even after they were deleted in later commits.
- **Dual Detection Engine:**
  - **Regex Rules:** Detects known secret formats (AWS Access Keys, GitHub Personal Access Tokens, Private Keys, Telegram Bot Tokens).
  - **Shannon Entropy:** Flags high-randomness strings (`H >= 4.5` bits/char, length `20+`) to catch custom or unknown tokens.
- **Smart Optimization:** Deduplicates identical file blobs by SHA-1 hash (`hexsha`) and skips binary files.
- **Clean CLI Interface:** Built with `argparse`, outputting rule name, file path, line number, and short commit hash.

---

## Project Structure

```text
secret_scanner/
├── cli.py                 # CLI entry point (argparse)
├── requirements.txt       # Project dependencies
└── scanner/
    ├── __init__.py
    ├── models.py          # Finding dataclass
    ├── entropy.py         # Shannon entropy calculation
    ├── rules.py           # Compiled regex rules
    ├── detector.py        # Line-level detection engine (regex + entropy)
    └── git_walker.py      # Git repository & commit history traversal
```

---

## Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/boikoms05-cmyk/secret_scanner.git
   cd secret_scanner
   ```

2. (Recommended) Create and activate a virtual environment:
   ```bash
   python -m venv venv
   # Windows:
   venv\Scripts\activate
   # macOS / Linux:
   source venv/bin/activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

---

## Usage

Run the scanner against any local Git repository:

```bash
python cli.py /path/to/local/repo
```

### Example Output

```text
Possible leaks found: 2

[AWS Access key] config.py:1 (commit 0b9da7f)
  Secret: AKIAIOSFODNN7EXAMPLE

[High Entropy String] config.py:2 (commit 0b9da7f)
  Secret: a8F9k2P0zQx7Lm4N9bR3wT6vY1cH5j
```

---

## How It Works

1. **Git Traversal (`git_walker.py`):** Iterates through every commit in the repository, inspects file `blob` objects, caches already-scanned blob hashes to avoid redundant work, and decodes text files line by line.
2. **Signature Matching (`rules.py`):** Matches each line against pre-compiled regular expressions for common secret formats.
3. **Entropy Analysis (`entropy.py`):** Extracts candidate token-like strings (`20+` chars) not already matched by regex rules and computes their Shannon entropy:

   $$H(X) = -\sum_{i=1}^{n} p_i \log_2(p_i)$$

---

## Roadmap

- [ ] Secret masking in terminal output (e.g., `AKIA****MPLE`)
- [ ] Non-zero exit code (`sys.exit(1)`) for CI/CD pipeline integration
- [ ] JSON / SARIF report export (`--output`)
- [ ] Configurable rules via YAML/JSON file