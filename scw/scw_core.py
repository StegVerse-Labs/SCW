"""
=== STEGVERSE FILE METADATA ===
sv_file: scw/scw_core.py
sv_kind: python
sv_module: SCW
sv_version: 4.1.0
sv_build_id: 20260812-124200Z
sv_epoch: 10
sv_parent_build: 20251125-000000Z
sv_hash: auto
sv_sig: svmeta:v1
=== END STEGVERSE FILE METADATA ===

SCW Core sovereign execution lane.

Production observation is local-filesystem only and is intended to run under the
single StegVerse heartbeat against already materialized repositories. GitHub
credentials are not accepted as production authority. Remote mutation remains
fail-closed until TV/TVC admits a bounded mutation executor.
"""

from __future__ import annotations

import json
import os
import pathlib

from .local_health import load_local_roots, scan_local_repositories
from .org_health import load_policy


def log(message: str) -> None:
    print(f"[SCW_CORE] {message}", flush=True)


def _token_guard() -> None:
    forbidden = [name for name in ("GH_TOKEN", "GITHUB_TOKEN", "HEALER_GH_TOKEN", "GH_STEGVERSE_AI_TOKEN") if os.getenv(name)]
    if forbidden:
        raise SystemExit(
            "BLOCKED_FORBIDDEN_GITHUB_CREDENTIAL_ENV: " + ",".join(sorted(forbidden))
        )


def _write_report(root: pathlib.Path, report: dict) -> pathlib.Path:
    out_dir = root / "reports"
    out_dir.mkdir(exist_ok=True)
    path = out_dir / "org_scan.json"
    path.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    return path


def run_org_scan(root: pathlib.Path) -> int:
    _token_guard()
    policy = load_policy(root)
    orgs = [value.strip() for value in os.getenv("SCW_ORGS", "StegVerse-Labs").split(",") if value.strip()]
    roots = load_local_roots()
    report = scan_local_repositories(roots, orgs, policy)
    path = _write_report(root, report)
    log(f"sovereign local org-scan complete: repos={len(report['repos'])} report={path}")
    return 0


def run_doctor(root: pathlib.Path) -> int:
    _token_guard()
    policy_path = root / "scw" / "policy.yml"
    if not policy_path.is_file():
        raise SystemExit("BLOCKED_SCW_POLICY_MISSING")
    try:
        load_policy(root)
    except Exception as exc:
        raise SystemExit(f"BLOCKED_SCW_POLICY_INVALID: {exc}") from exc
    print(
        json.dumps(
            {
                "state": "COMPLETE",
                "mode": "SOVEREIGN_LOCAL_DOCTOR",
                "credential_authority": "TV/TVC",
                "github_token_required": False,
                "remote_mutation_authority": False,
            },
            sort_keys=True,
        )
    )
    return 0


def run_autopatch() -> int:
    _token_guard()
    raise SystemExit(
        "BLOCKED_TV_TVC_MUTATION_EXECUTOR_REQUIRED: autopatch cannot use GitHub API, token-bearing clone, push, or PR creation"
    )


def main() -> int:
    root = pathlib.Path(os.getenv("SCW_ROOT") or os.getenv("GITHUB_WORKSPACE") or ".").expanduser().resolve()
    command = os.getenv("SCW_CMD", "org-scan").strip().lower()
    if command == "org-scan":
        return run_org_scan(root)
    if command == "doctor":
        return run_doctor(root)
    if command == "autopatch":
        return run_autopatch()
    raise SystemExit(f"Unknown SCW_CMD={command}")


if __name__ == "__main__":
    raise SystemExit(main())
