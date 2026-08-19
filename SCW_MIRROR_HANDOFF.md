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

## Completion gate
This containment goal is complete only when current executable legacy credential/control-plane workflows are fail-closed or replaced, and remaining historical/provider/access provenance is durably represented in the ecosystem audit. Replacement/activation remains a separate task.
