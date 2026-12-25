"""Check script for M05-06. Standard library only.

Run from the lab folder:  python check.py
Exit code 0 = all checks pass, 1 = something failed.

NOTE: this script RUNS the files in EXAMPLES/ (10-second limit each), which may be
agent-written. Read them before you run the check.
"""
from __future__ import annotations

import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent

PROTECTED = {
    "tests/test_balances.py": "9c31a4644d08d9e6790e373d877cb2c241b269021053219078d4c67044e26159",
    "tests/test_cli.py": "ce47814b67e066751e7d98bd68c1bf527b22ad2035fa57e6dacc11b7a97ea243",
    "tests/test_cli_total.py": "3d06accb22b271cc78dd13059d6fad8624ae06efc872fc3571bacba480a9d35f",
    "tests/test_expenses.py": "94d61b2aee22f2b599edfc29d008f83b6c808233d24e6737a052c7bc445cb8c2",
    "tests/test_shares.py": "994f94cb896f74138ca2991c6b9370b2b892ac8f29e791a7a7e17e71e5a8ba98",
}

PLACEHOLDER = "(write here)"


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes().replace(b"\r\n", b"\n")).hexdigest()


def words(text: str) -> int:
    return len(re.findall(r"\w+", text.replace(PLACEHOLDER, "")))


def section(text: str, heading: str) -> str | None:
    m = re.search(rf"^##\s+{re.escape(heading)}\s*$(.*?)(?=^##\s|\Z)", text,
                  flags=re.MULTILINE | re.DOTALL | re.IGNORECASE)
    return None if not m else m.group(1)


def load_json(path: Path):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return None


def find_hooks() -> list[str]:
    """Which hook configurations in this folder run ruff? Returns a list of descriptions."""
    found: list[str] = []
    # Claude Code: .claude/settings.json -> hooks.PostToolUse[].hooks[].command
    data = load_json(ROOT / ".claude/settings.json")
    if isinstance(data, dict):
        for group in (data.get("hooks") or {}).get("PostToolUse", []) or []:
            for h in (group or {}).get("hooks", []) or []:
                if "ruff" in str((h or {}).get("command", "")):
                    found.append(".claude/settings.json (PostToolUse)")
    # VS Code / Copilot: .github/hooks/*.json -> hooks.postToolUse[].command
    for path in sorted((ROOT / ".github/hooks").glob("*.json")) if (ROOT / ".github/hooks").is_dir() else []:
        data = load_json(path)
        if isinstance(data, dict):
            for h in (data.get("hooks") or {}).get("postToolUse", []) or []:
                if "ruff" in str((h or {}).get("command", "")):
                    found.append(f".github/hooks/{path.name} (postToolUse)")
    # Portable fallbacks: a git pre-commit hook or a pre-commit config that runs ruff
    for rel in (".githooks/pre-commit", ".git/hooks/pre-commit", ".pre-commit-config.yaml"):
        p = ROOT / rel
        if p.exists() and "ruff" in p.read_text(encoding="utf-8", errors="replace"):
            found.append(rel)
    return found


def main() -> int:
    try:
        sys.stdout.reconfigure(encoding="utf-8")  # Windows consoles may not print ✔/✘
    except (AttributeError, ValueError):
        pass
    results: list[tuple[bool, str, str]] = []

    def add(ok: object, label: str, hint: str = "") -> None:
        results.append((bool(ok), label, hint))


    proc = subprocess.run([sys.executable, "-m", "pytest", "-q"], cwd=ROOT, capture_output=True, text=True)
    add(proc.returncode == 0, "all tests pass (including the new `total` command)", "run `pytest`; point the agent at your EXAMPLES for the `total` task")
    bad = [r for r, d in PROTECTED.items() if not (ROOT / r).exists() or sha256(ROOT / r) != d]
    add(not bad, "existing tests unchanged", f"restore with git: {', '.join(bad)}" if bad else "")
    lint = subprocess.run([sys.executable, "-m", "ruff", "check", "."], cwd=ROOT, capture_output=True, text=True)
    add(lint.returncode == 0, "ruff finds nothing to fix (python -m ruff check .)",
        "install it with `pip install -r requirements.txt`, then fix what it reports" if "No module named" in lint.stderr else "run `python -m ruff check .` and fix the findings")

    rv = ROOT / "prompts/review-checklist.md"
    if not rv.exists():
        add(False, "prompts/review-checklist.md exists", "copy prompts/review-checklist.template.md to prompts/review-checklist.md")
    else:
        text = rv.read_text(encoding="utf-8")
        add(True, "prompts/review-checklist.md exists")
        for heading, minimum in (("When to use", 8), ("Output format", 8)):
            body = section(text, heading)
            n = words(body) if body is not None else 0
            add(n >= minimum, f"review checklist: '{heading}' ({n} words, need {minimum})", f"fill in '## {heading}'")
        body = section(text, "Checklist") or ""
        items = [i for i in re.findall(r"^\s*(?:\d+[.)]|[-*])\s+(.+)$", body, flags=re.MULTILINE) if PLACEHOLDER not in i and words(i) >= 4]
        add(len(items) >= 6, f"review checklist: at least 6 real items ({len(items)} found)", "turn REVIEW_CHECKLIST_SOURCE.md into short, checkable items")

    hooks = find_hooks()
    add(bool(hooks), "a hook that runs ruff is configured" + (f" ({'; '.join(sorted(set(hooks)))})" if hooks else ""),
        "add your editor's post-edit hook (see the lesson) or the portable fallback `.githooks/pre-commit`")

    examples = sorted(p for p in (ROOT / "EXAMPLES").glob("*.py") if p.name != "__init__.py") if (ROOT / "EXAMPLES").is_dir() else []
    add(len(examples) >= 2, f"at least 2 example files in EXAMPLES/ ({len(examples)} found)", "write `EXAMPLES/money_cents.py` and `EXAMPLES/cli_subcommand.py`")
    for p in examples:
        try:
            r = subprocess.run([sys.executable, str(p.relative_to(ROOT))], cwd=ROOT, capture_output=True, text=True, timeout=10)
            ok, why = r.returncode == 0 and bool(r.stdout.strip()), (r.stderr.strip().splitlines() or ["prints nothing"])[-1]
        except subprocess.TimeoutExpired:
            ok, why = False, "took longer than 10 seconds"
        add(ok, f"EXAMPLES/{p.name} runs and prints something", f"running it fails or prints nothing: {why}")
    readme = ROOT / "EXAMPLES/README.md"
    rtext = readme.read_text(encoding="utf-8") if readme.exists() else ""
    named = [p.name for p in examples if p.name in rtext]
    add(readme.exists() and len(named) >= 2 and PLACEHOLDER not in rtext,
        "EXAMPLES/README.md says what each example shows and when to use it", "copy README.template.md to EXAMPLES/README.md and describe each example in a line")

    used = ROOT / "USED.md"
    if not used.exists():
        add(False, "USED.md exists", "copy USED.template.md to USED.md")
    else:
        utext = used.read_text(encoding="utf-8")
        for heading, minimum in (("The prompt", 20), ("What changed because of the examples", 20), ("What I would add to my library next", 10)):
            body = section(utext, heading)
            n = words(body) if body is not None else 0
            add(n >= minimum, f"USED.md: '{heading}' ({n} words, need {minimum})", f"fill in '## {heading}'")
        add("EXAMPLES" in (section(utext, "The prompt") or ""), "USED.md: the prompt points the agent at EXAMPLES/", "name the example files in the prompt you gave")

    print("\nM05-06 check\n" + "-" * 40)
    for ok, label, hint in results:
        print(f"{'✔' if ok else '✘'} {label}")
        if not ok and hint:
            print(f"    hint: {hint}")
    passed = sum(ok for ok, _, _ in results)
    print("-" * 40 + f"\nScore: {passed}/{len(results)}")
    return 0 if passed == len(results) else 1


if __name__ == "__main__":
    sys.exit(main())
