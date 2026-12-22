import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def test_sync_module_help_runs():
    result = subprocess.run(
        [sys.executable, "-m", "pipeline.sync", "--help"],
        cwd=ROOT,
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 0, result.stderr
    assert "--trigger" in result.stdout
    assert "--offline" in result.stdout


def test_documented_and_workflow_invocations_use_module():
    files = [
        ROOT / ".github" / "workflows" / "sync.yml",
        ROOT / ".github" / "workflows" / "test.yml",
        ROOT / "README.md",
    ]
    for path in files:
        text = path.read_text(encoding="utf-8")
        assert "pipeline/sync.py" not in text, f"{path.name} still invokes pipeline/sync.py as a script"
        assert "-m pipeline.sync" in text, f"{path.name} should invoke python -m pipeline.sync"


def test_pr_workflow_skips_stale_snapshot_push():
    text = (ROOT / ".github" / "workflows" / "test.yml").read_text(encoding="utf-8")
    assert "poppler-utils" in text
    assert "site_stale" in text
