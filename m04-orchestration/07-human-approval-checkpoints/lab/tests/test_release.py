"""Tests for release.py itself (they use their own tiny policy, not yours)."""
import subprocess
import sys
from pathlib import Path

import release

HERE = Path(__file__).resolve().parent.parent

POLICY = "\n".join(
    ["| Step | Category | Approval | Approver | Evidence |", "|---|---|---|---|---|"]
    + [f"| S{i} | build | {'yes' if i == 2 else 'no'} | lead | the diff and the test results |" for i in range(10)]
)


def run(tmp_path, answers):
    (tmp_path / "CHECKPOINTS.md").write_text(POLICY, encoding="utf-8")
    p = subprocess.run([sys.executable, str(HERE / "release.py")], cwd=tmp_path, input=answers,
                       capture_output=True, text=True, encoding="utf-8", timeout=60)
    assert p.returncode == 0
    return (tmp_path / "DRYRUN_LOG.md").read_text(encoding="utf-8")


def test_parse_policy_reads_all_rows():
    p = release.parse_policy(POLICY)
    assert len(p) == 10 and p["S2"]["approval"] == "yes" and p["S0"]["approver"] == "lead"


def test_approve_completes(tmp_path):
    log = run(tmp_path, "approve Dana\n")
    assert "result: COMPLETED" in log and "APPROVED | Dana" in log


def test_deny_stops_and_records(tmp_path):
    log = run(tmp_path, "deny Dana\n")
    assert "result: STOPPED" in log and "DENIED" in log and "| S3 |" not in log


def test_silence_is_deny(tmp_path):
    assert "DENIED" in run(tmp_path, "")


def test_approve_without_name_is_not_approval(tmp_path):
    assert "APPROVED" not in run(tmp_path, "approve\n")
