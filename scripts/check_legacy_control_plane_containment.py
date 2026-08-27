#!/usr/bin/env python3
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORKFLOWS = [
    ".github/workflows/release.yml",
    ".github/workflows/ai-review.yml",
    ".github/workflows/guardrails.yml",
    ".github/workflows/newline-healer.yml",
    ".github/workflows/workflows-state-snapshot.yml",
    ".github/workflows/workflows-ai-review.yml",
    ".github/workflows/workflows-auto-quarantine.yml",
    ".github/workflows/workflows-first-aid.yml",
    ".github/workflows/workflows-first-aid-sweep.yml",
    ".github/workflows/scw_orchestrator.yml",
    ".github/workflows/forward-to-bridge.yml",
    ".github/workflows/uptime.yml",
]
FORBIDDEN = (
    "contents: write",
    "pull-requests: write",
    "issues: write",
    "git push",
    "secrets.",
    "semantic-release",
    "id-token: write",
    "sticky-pull-request-comment",
    "actions/github-script",
)

CI_PATH = ROOT / ".github/workflows/ci.yml"

failures = []
for rel in WORKFLOWS:
    path = ROOT / rel
    if not path.is_file():
        failures.append(f"missing:{rel}")
        continue
    text = path.read_text(encoding="utf-8")
    if "permissions: {}" not in text:
        failures.append(f"permissions_not_empty:{rel}")
    for marker in FORBIDDEN:
        if marker in text:
            failures.append(f"forbidden:{marker}:{rel}")

if not CI_PATH.is_file():
    failures.append("missing:.github/workflows/ci.yml")
else:
    ci = CI_PATH.read_text(encoding="utf-8")
    if "permissions:\n  contents: read" not in ci:
        failures.append("ci_not_read_only")
    for marker in ("deploy_orchestrator.sh", "publish_status.sh", "contents: write", "git push", "secrets."):
        if marker in ci:
            failures.append(f"ci_forbidden:{marker}")

result = {
    "state": "PASS" if not failures else "FAIL",
    "credential_authority": "TV/TVC",
    "github_actions_control_plane_authority": "NONE",
    "checked_workflows": len(WORKFLOWS),
    "failures": failures,
}
print(json.dumps(result, sort_keys=True))
raise SystemExit(0 if not failures else 1)
