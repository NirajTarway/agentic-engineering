import subprocess
import sys
from pathlib import Path

SCRIPT = Path(__file__).resolve().parent.parent / "commit_msg_check.py"


def run(tmp_path, message):
    f = tmp_path / "MSG"
    f.write_text(message, encoding="utf-8")
    return subprocess.run([sys.executable, str(SCRIPT), str(f)], capture_output=True, text=True, timeout=30)


def test_accepts_a_spec_reference(tmp_path):
    assert run(tmp_path, "Add thing\n\nSpec: SPEC-1\n").returncode == 0


def test_rejects_a_missing_reference(tmp_path):
    r = run(tmp_path, "Add thing\n")
    assert r.returncode == 1 and "Spec:" in r.stderr


def test_merge_commits_are_exempt(tmp_path):
    assert run(tmp_path, "Merge branch 'x'\n").returncode == 0
