# SCW Mirror Handoff

Status: active continuation record
Repository: StegVerse-Labs/SCW
Default branch: main

## Session decisions preserved

- All active repositories formerly referenced under `StegVerse/*` are now under `StegVerse-Labs/*`; this session's target repository is `StegVerse-Labs/SCW`.
- The immediate operating priority is to eliminate repeated manual GitHub Actions troubleshooting through automation and AI-entity review.
- The selected AI-review default is direct repair and commit to `main` for permitted low-risk workflow repairs.
- Requested first review scope: workflow validity, missing `workflow_dispatch`, malformed heredoc/shell blocks, state drift, file hashing/change classification, failure heatmaps, and dead-code/script optimization.
- The user approved use of repository secrets for `GH_STEGVERSE_AI_TOKEN` and `OPENAI_API_KEY`.
- The State Engine direction is a single append-only event/state model covering workflow runs, file mutations, before/after hashes, expected versus observed mutations, success/failure/partial outcomes, provenance, and later cross-device endpoint state transfer.
- File creation/update should converge on a single controlled mutation-authority workflow family; other workflows should emit intents rather than mutate files directly.

## Healer single-scheduler migration

- Sole managed scheduling authority: `StegVerse-Labs/StegVerse-Healer`.
- `.github/workflows/uptime.yml` is now `workflow_dispatch` only. Its retained logic remains:
  - install `requests`;
  - run `scripts/status/uptime_probe.py`;
  - run `scripts/status/publish_status.sh`;
  - make no repository commit or push.
- `.github/workflows/scw_orchestrator.yml` is now `workflow_dispatch` only and accepts:
  - `cmd`: `org-scan | autopatch | doctor`;
  - `orgs`: comma-separated organizations;
  - `dry_run`: boolean, default `true`.
- The SCW orchestrator defaults to `org-scan`, `StegVerse-Labs`, and observation-only mode. Report commits occur only when `dry_run=false` is explicitly dispatched.
- `StegVerse-Healer/data/orchestrator_targets.json` now targets `scw_orchestrator.yml` with `cmd=org-scan`, `orgs=StegVerse-Labs`, and `dry_run=true`.
- Required uptime monitoring is preserved, but its future clock must be represented by Healer configuration rather than an SCW-local schedule.
- No obsolete SCW workflow was replaced with a stub because both inspected workflows retain active logic.

## Completed work and evidence

Recent durable commits include:

- `dbe2f22c7a291e6fee4331a85eb79464a8ad1336` — created `workflows-ai-review.yml`.
- `66db7a73bca2fa54e239fbbca76daa70369fadc9`, `94fa8c116a660a186012ba19d5830fd20b2d528f`, `2283f04ac0685edd7f9ea080bb1f848456146d06`, and `b943dc85f369c6259d7750ff7f187cfc65b3933a` — subsequent AI-review workflow updates.
- `ad7611384fccfbc2553fb44a31d5c9af2013379b` — created `workflows-auto-quarantine.yml`.
- `be0c73fc5c310da5f15842f88a2f352bb582aed8` — updated `workflows-first-aid-sweep.yml`.
- `e39e70f0caa2439a805444b72555a2654df4d04e` — removed the SCW-local uptime schedule while preserving probe and publication behavior.
- `caeaff52297070bdfcd55ec69b7abba7d2048e62` — removed the SCW-local orchestrator schedule, made observation mode the default, and recorded the dispatch boundary in job summaries.
- A minimal AI-review stub was manually dispatched successfully in `StegVerse-Labs/SCW`, confirming `workflow_dispatch` and the Actions UI are functional for a valid workflow.
- The State Snapshot workflow generated `.github/docs/STATE_SNAPSHOT.md` and `.steg/state/latest_per_workflow.json` during a successful run, although earlier commit-step path logic did not persist all generated artifacts.

## Discovered blockers

1. `.github/docs/AI_REVIEW_SUMMARY.md` and `.steg/state/ai_review_last_run.json` were expected from the expanded AI-review workflow but were not observed in the repository after the run.
2. The likely unresolved boundary is between runtime file generation and durable commit/push: verify that the generation step writes the exact paths, that `.gitignore` does not exclude `.steg/`, that the commit step stages the exact files, and that the push succeeds.
3. Several historical workflows repeatedly failed in commit steps with `syntax error: unexpected end of file`; do not assume trailing-newline loss as the root cause without inspecting the actual generated shell script. Missing `fi`, malformed heredocs, or prior automated rewrites remain plausible causes.
4. Earlier workflow scripts used PyYAML in ways that may coerce the YAML key `on` into a boolean under YAML 1.1 semantics. Any serializer that rewrites workflow files must preserve GitHub Actions trigger syntax and must not mass-rewrite valid workflows without round-trip tests.
5. Quarantining syntactically broken workflows is acceptable as containment, but replacement stubs must not erase the only durable copy of original workflow logic. Preserve originals outside `.github/workflows/` with hashes and provenance.
6. `HEALER_GH_TOKEN` availability for cross-repository dispatch has not been verified.
7. A controlled Healer-to-SCW dispatch has not yet been observed, so registry status is observation-mode configured rather than activation-verified.
8. Healer does not yet have a separate cadence target for `uptime.yml`; the local clock is removed, but a central replacement cadence still must be installed before uptime monitoring can be considered fully restored.

## Required next actions

Owner: successor SCW automation/AI-review session unless explicitly reassigned.

1. Verify Healer can dispatch `scw_orchestrator.yml` with the configured observation-only inputs.
2. Record the resulting run ID, conclusion, command, organizations, and dry-run state in a machine-readable Healer receipt.
3. Add an explicit Healer-managed uptime dispatch cadence for `.github/workflows/uptime.yml` or a functionally equivalent central probe target.
4. Run the Healer quiet enforcer and verify SCW has zero `schedule:` triggers.
5. Fetch the current `.github/workflows/workflows-ai-review.yml` from `main` and validate its exact content before further edits.
6. Inspect `.gitignore` for `.steg` exclusions.
7. Run or inspect the AI-review workflow and capture generation-step logs, staging status, cached diff names, commit SHA, and push result.
8. Persist `.github/docs/AI_REVIEW_SUMMARY.md` and the required `.steg/state/ai_review_*.json` records if generation succeeds.
9. Add pre/post file snapshots and canonical SHA-256 hashing around every mutation-authority task.
10. Introduce a machine-readable mutation intent schema and route later file creation/update through the controlled writer family.
11. Only after deterministic validation and audit receipts should broader direct-to-main repair be enabled.

## Pending validation

- Confirm whether `OPENAI_API_KEY` and `GH_STEGVERSE_AI_TOKEN` exist and have intended least-privilege scopes. Never print either secret.
- Confirm the expanded AI review can create its state/docs outputs and persist them on `main`.
- Confirm any direct-to-main auto-fix has deterministic validation, rollback metadata, and an auditable pre/post state record.
- Confirm Healer can dispatch the selected SCW entrypoint using `HEALER_GH_TOKEN`.
- Confirm SCW contains zero unauthorized schedules after migration.
- Confirm centrally scheduled uptime behavior produces the same retained probe/publication result without repository mutation.

## Permitted continuation scope

The successor may inspect, validate, and repair SCW workflow automation; create state-engine tracking artifacts; implement deterministic low-risk workflow fixes; adapt event-driven Healer entrypoints; migrate required schedules to Healer; and record validation receipts. High-risk deployment, secret, release, or cross-repository mutation requires explicit policy/authority checks before direct commit.

## Remaining installation targets

Within `StegVerse-Labs/SCW`:

- Durable AI-review output generation and commit path.
- State Engine pre/post mutation tracking.
- Controlled single-writer intent/apply architecture.
- AI-review escalation for quarantined workflows.
- Verified Healer-to-SCW dispatch receipt.
- Healer-managed uptime cadence.
- Zero-schedule quiet-enforcer verification.

Future ecosystem destinations, after SCW stabilization:

- StegCore state/authority integration.
- TokenVault permission and provenance integration.
- Patent-research/writer entity.
- Biz-development/funding entity.
- StegTalk and other product module workers.

## Archival trigger

This handoff is the authoritative continuation source. Future work must proceed from this file, repository history, Actions logs, Healer registry state, and created issues/receipts; conversation context is not required after the listed scheduler migration findings are preserved here.
