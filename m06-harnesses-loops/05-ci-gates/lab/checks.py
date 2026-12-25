"""One command for every static check: python checks.py"""
import subprocess
import sys

COMMANDS = [
    [sys.executable, "-m", "ruff", "check", "src", "tests"],
    [sys.executable, "-m", "mypy", "src"],
    [sys.executable, "-m", "pytest", "-q"],
]


def main() -> int:
    failed = 0
    for cmd in COMMANDS:
        print("$", " ".join(cmd[1:]))
        if subprocess.run(cmd).returncode != 0:
            failed += 1
    print("FAILED" if failed else "all checks passed")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
