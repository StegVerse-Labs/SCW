# SCW Mirror Handoff

Status: ACTIVE — LEGACY CREDENTIAL-AUTHORITY CONTAINMENT
Established: 2026-08-19

## Repository identity
- Repository: `StegVerse-Labs/SCW`
- This is distinct from `StegVerse-Labs/StegVerse-SCW`.
- Live repository state and this handoff override legacy README instructions when they conflict.

## Audit determination
The legacy repository was designed around generic PAT-backed organization visibility checks and cross-repository autopatch mutation. Those credential/control semantics conflict with the current ecosystem boundary:
- StegVerse is primary.
- TV/TVC is the sole credential/secret/token authority.
- NON-TV/TVC credential authority is not allowed.
- GitHub Actions may validate/transport evidence but is not production/runtime/control-plane authority.

Legacy scripts/templates are retained as historical evidence unless a later governed migration proves they are safe to delete. Executable credential-bearing workflows must fail closed until replaced by bounded TV/TVC capabilities.

## Required current work
1. Inventory `.github/workflows/**` and identify executable generic-token/control-plane paths.
2. Contain live generic PAT-backed mutation or credential-validation workflows.
3. Preserve historical source for audit/reconstruction.
4. Record successor requirements in `StegVerse-Labs/footprint-auditor`.
5. Do not claim replacement or activation from containment alone.

## Authority boundary
No legacy PAT name, repository secret, GitHub-hosted token, or workflow self-test confers TV/TVC authority. Future cross-repository mutation requires an admitted TV/TVC capability bound to exact caller, target repository, ref/branch, operation, expiry/reference, and non-secret receipt.



## Hosted control-plane containment pass — 2026-08-27

The current workflow inventory was re-read before mutation. The following live GitHub-hosted mutation/release surfaces were still granting repository write or release behavior and have now been converted to fail-closed compatibility markers on the active containment branch:

```text
.github/workflows/release.yml
.github/workflows/ai-review.yml
.github/workflows/guardrails.yml
.github/workflows/newline-healer.yml
.github/workflows/workflows-state-snapshot.yml
.github/workflows/workflows-ai-review.yml
.github/workflows/workflows-auto-quarantine.yml
.github/workflows/workflows-first-aid.yml
.github/workflows/workflows-first-aid-sweep.yml
```

Already-contained hosted surfaces were preserved:

```text
.github/workflows/scw_orchestrator.yml
.github/workflows/forward-to-bridge.yml
.github/workflows/uptime.yml
```

Current containment invariant:

```text
credential authority: TV/TVC ONLY
GitHub Actions production/runtime/control-plane authority: NONE
hosted repository mutation authority in contained surfaces: NONE
hosted release/tag authority: NONE
generic PAT/GITHUB_TOKEN production substitution: PROHIBITED
historical source reconstruction: PRESERVED outside active workflow authority
```

Machine validation:

```text
scripts/check_legacy_control_plane_containment.py
tests/test_legacy_control_plane_containment.py
.github/workflows/legacy-control-plane-containment.yml
```

The current pass also discovered that `ai-review.yml` attempted hosted PR-comment mutation and `guardrails.yml` attempted hosted issue creation; both are now fail-closed compatibility markers. The checker requires empty workflow permissions for the contained set and rejects `contents: write`, `pull-requests: write`, `issues: write`, `git push`, `secrets.`, `semantic-release`, and `id-token: write` in those active hosted surfaces.

The same pass found that `.github/workflows/ci.yml` chained a hosted `deploy_orchestrator.sh` job into `publish_status.sh`. That chain is now validation-only with read-only contents permission, non-persistent checkout credentials, Python compilation, and the containment checker. CI no longer owns deployment, status-publication, or repository-mutation authority.

This is containment only. It does not create the resident TV/TVC successor mutation/release capability and does not claim runtime activation.


## Completion gate
This containment goal is complete only when current executable legacy credential/control-plane workflows are fail-closed or replaced, and remaining historical/provider/access provenance is durably represented in the ecosystem audit. Replacement/activation remains a separate task.
