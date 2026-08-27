import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def test_legacy_control_plane_containment():
    result = subprocess.run(
        [sys.executable, "scripts/check_legacy_control_plane_containment.py"],
        cwd=ROOT,
        capture_output=True,
        text=True,
        check=False,
    )
    assert result.returncode == 0, result.stdout + result.stderr
    payload = json.loads(result.stdout)
    assert payload["state"] == "PASS"
    assert payload["credential_authority"] == "TV/TVC"
    assert payload["github_actions_control_plane_authority"] == "NONE"
    assert payload["checked_workflows"] >= 10
