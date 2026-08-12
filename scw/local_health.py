from __future__ import annotations

import datetime as dt
import fnmatch
import json
import os
from pathlib import Path
from typing import Any, Dict, Iterable

from .risk import RiskInputs, score as risk_score
from .svmeta import SvMeta


def _glob_any(name: str, patterns: list[str]) -> bool:
    return any(fnmatch.fnmatch(name, pattern) for pattern in patterns)


def _semver_tuple(value: str) -> tuple[int, int, int]:
    parts = value.split(".")
    normalized = []
    for part in (parts + ["0", "0", "0"])[:3]:
        normalized.append(int(part) if part.isdigit() else 0)
    return tuple(normalized)  # type: ignore[return-value]


def _stale(policy_epoch: int, minimum: str, meta: SvMeta) -> bool:
    return meta.sv_epoch < policy_epoch or _semver_tuple(meta.sv_version) < _semver_tuple(minimum)


def load_local_roots(raw: str | None = None) -> dict[str, Path]:
    value = raw if raw is not None else os.getenv("STEGVERSE_REPO_ROOTS_JSON", "")
    if not value.strip():
        raise ValueError("STEGVERSE_REPO_ROOTS_JSON is required for sovereign local org-scan")
    parsed = json.loads(value)
    if not isinstance(parsed, dict) or not parsed:
        raise ValueError("STEGVERSE_REPO_ROOTS_JSON must be a non-empty object")
    result: dict[str, Path] = {}
    for repo, path_value in parsed.items():
        if not isinstance(repo, str) or not isinstance(path_value, str) or not repo or not path_value:
            raise ValueError("repository root map entries must be non-empty string pairs")
        path = Path(path_value).expanduser().resolve()
        if not path.is_dir():
            raise ValueError(f"local repository root is unavailable: {repo} -> {path}")
        result[repo] = path
    return result


def _scan_repo(full_name: str, root: Path, policy: dict[str, Any]) -> dict[str, Any]:
    policy_epoch = int(policy["policy_epoch"])
    minimum = str(policy.get("min_versions", {}).get("workflow", "0.0.0"))
    required_files = policy.get("required_files", [])
    if not isinstance(required_files, list):
        raise ValueError("policy.required_files must be a list")

    report: dict[str, Any] = {
        "repo": full_name,
        "ref": "LOCAL_MATERIALIZED",
        "root": str(root),
        "scanned_utc": dt.datetime.now(dt.timezone.utc).isoformat().replace("+00:00", "Z"),
        "structure_queue": [],
        "logic_queue": [],
        "notes": ["source=local_materialized_repository", "github_token_required=false"],
        "index_present": (root / "scw/file_index.json").is_file(),
    }

    for spec in required_files:
        if not isinstance(spec, dict) or not isinstance(spec.get("path"), str):
            continue
        rel = spec["path"]
        target = (root / rel).resolve()
        try:
            target.relative_to(root)
        except ValueError:
            raise ValueError(f"required path escapes repository root: {rel}")
        depends = spec.get("depends_on_secrets", [])
        action = None
        reason = None
        meta: SvMeta | None = None
        if not target.is_file():
            action = "add"
            reason = "missing_required_local"
        else:
            try:
                meta = SvMeta.from_text(target.read_text(encoding="utf-8", errors="replace"))
            except Exception:
                meta = SvMeta.from_text("")
            if _stale(policy_epoch, minimum, meta):
                action = "replace"
                reason = "stale_metadata_local"
        if action is None:
            continue
        item = {
            "path": rel,
            "action": action,
            "reason": reason,
            "wanted_epoch": policy_epoch,
            "wanted_version": minimum,
            "meta_found": meta.__dict__ if meta else {},
            "depends_on_secrets": depends if isinstance(depends, list) else [],
            "risk_score": risk_score(RiskInputs(freshness_risk=1.0)),
        }
        queue_name = "structure_queue" if _glob_any(rel, policy.get("structure_allowlist_globs", [])) else "logic_queue"
        report[queue_name].append(item)
    return report


def scan_local_repositories(roots: dict[str, Path], orgs: Iterable[str], policy: dict[str, Any]) -> dict[str, Any]:
    selected_orgs = {value.strip() for value in orgs if value.strip()}
    out: dict[str, Any] = {
        "sig": "orgscan:v4-local",
        "generated_utc": dt.datetime.now(dt.timezone.utc).isoformat().replace("+00:00", "Z"),
        "policy_epoch": int(policy["policy_epoch"]),
        "source": "LOCAL_MATERIALIZED_REPOSITORIES",
        "credential_authority": "TV/TVC",
        "github_token_required": False,
        "repos": [],
        "fix_queue": {"sig": "fixqueue:v1", "items": []},
    }
    for full_name in sorted(roots):
        org = full_name.split("/", 1)[0] if "/" in full_name else ""
        if selected_orgs and org not in selected_orgs:
            continue
        if _glob_any(full_name, policy.get("exclude_repos_globs", [])):
            continue
        rep = _scan_repo(full_name, roots[full_name], policy)
        out["repos"].append(rep)
        for item in rep["structure_queue"]:
            out["fix_queue"]["items"].append({
                "repo": full_name,
                "path": item["path"],
                "action": item["action"],
                "reason": item["reason"],
                "wanted_epoch": item["wanted_epoch"],
                "wanted_version": item["wanted_version"],
                "status": "pending_tv_tvc_mutation_authority",
                "last_attempt_utc": None,
                "risk_score": item["risk_score"],
            })
        for item in rep["logic_queue"]:
            out["fix_queue"]["items"].append({
                "repo": full_name,
                "path": item["path"],
                "action": "triage",
                "reason": item["reason"],
                "wanted_epoch": item["wanted_epoch"],
                "wanted_version": item["wanted_version"],
                "status": "triage",
                "last_attempt_utc": None,
                "risk_score": item["risk_score"],
            })
    if not out["repos"]:
        raise ValueError("no locally materialized repositories matched SCW_ORGS")
    return out
