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
- The initial scheduler scan found automatic schedules in:
  - `.github/workflows/uptime.yml`
  - `.github/workflows/scw_orchestrator.yml`
- Neither schedule may be removed until its purpose, referenced scripts, secrets, artifacts, and replacement dispatch route are reconstructed.
- SCW remains disabled in `StegVerse-Healer/data/orchestrator_targets.json` until a verified existing workflow or new event-driven entrypoint is installed.
- The preferred migration is to adapt an existing SCW orchestrator to `workflow_dispatch` rather than add an unnecessary duplicate workflow.
- Required uptime monitoring must be preserved by moving only its clock to Healer, not by deleting its checks.
- Obsolete workflow paths may use `StegVerse-Healer/templates/disabled_legacy_workflow.yml` only after retained logic is migrated and provenance is recorded.

## Completed work and evidence

Recent durable commits include:

- `dbe2f22c7a291e6fee4331a85eb79464a8ad1336` — created `workflows-ai-review.yml`.
- `66db7a73bca2fa54e239fbbca76daa70369fadc9`, `94fa8c116a660a186012ba19d5830fd20b2d528f`, `2283f04ac0685edd7f9ea080bb1f848456146d06`, and `b943dc85f369c6259d7750ff7f187cfc65b3933a` — subsequent AI-review workflow updates.
- `ad7611384fccfbc2553fb44a31d5c9af2013379b` — created `workflows-auto-quarantine.yml`.
- `be0c73fc5c310da5f15842f88a2f352bb582aed8` — updated `workflows-first-aid-sweep.yml`.
- A minimal AI-review stub was manually dispatched successfully in `StegVerse-Labs/SCW`, confirming `workflow_dispatch` and the Actions UI are functional for a valid workflow.
- The State Snapshot workflow generated `.github/docs/STATE_SNAPSHOT.md` and `.steg/state/latest_per_workflow.json` during a successful run, although earlier commit-step path logic did not persist all generated artifacts.

## Discovered blockers

1. `.github/docs/AI_REVIEW_SUMMARY.md` and `.steg/state/ai_review_last_run.json` were expected from the expanded AI-review workflow but were not observed in the repository after the run.
2. The likely unresolved boundary is between runtime file generation and durable commit/push: verify that the generation step writes the exact paths, that `.gitignore` does not exclude `.steg/`, that the commit step stages the exact files, and that the push succeeds.
3. Several historical workflows repeatedly failed in commit steps with `syntax error: unexpected end of file`; do not assume trailing-newline loss as the root cause without inspecting the actual generated shell script. Missing `fi`, malformed heredocs, or prior automated rewrites remain plausible causes.
4. Earlier workflow scripts used PyYAML in ways that may coerce the YAML key `on` into a boolean under YAML 1.1 semantics. Any serializer that rewrites workflow files must preserve GitHub Actions trigger syntax and must not mass-rewrite valid workflows without round-trip tests.
5. Quarantining syntactically broken workflows is acceptable as containment, but replacement stubs must not erase the only durable copy of original workflow logic. Preserve originals outside `.github/workflows/` with hashes and provenance.
6. The bodies and dependency graphs of `uptime.yml` and `scw_orchestrator.yml` have not yet been fully reconstructed for scheduler migration.
7. `HEALER_GH_TOKEN` availability for cross-repository dispatch has not been verified.

## Required next actions

Owner: successor SCW automation/AI-review session unless explicitly reassigned.

1. Fetch the current `.github/workflows/workflows-ai-review.yml` from `main` and validate its exact content before further edits.
2. Inspect `.gitignore` for `.steg` exclusions.
3. Run or inspect the AI-review workflow and capture:
   - generation-step log lines for both required output paths;
   - `git status --porcelain` before and after staging;
   - `git diff --cached --name-status`;
   - commit SHA and push result.
4. Persist these files if generation succeeds:
   - `.github/docs/AI_REVIEW_SUMMARY.md`
   - `.steg/state/ai_review_last_run.json`
   - `.steg/state/ai_review_latest.json`
   - `.steg/state/ai_review_history.json`
5. If generation fails, move the embedded Python into a versioned script under `scripts/` and unit-test it independently before invoking from Actions.
6. Add pre/post file snapshots and canonical SHA-256 hashing around every mutation-authority task, with explicit expected mutation class and observed outcome (`success`, `partial_success`, `partial_failure`, `failure`).
7. Introduce a machine-readable mutation intent schema and route all later file creation/update through the controlled writer family.
8. Only after the AI-review artifacts are durably produced should the workflow be allowed to make broader direct-to-main repairs.
9. Fetch and reconstruct `.github/workflows/uptime.yml` and `.github/workflows/scw_orchestrator.yml` completely.
10. Select or adapt the SCW Healer-dispatched entrypoint and record its accepted inputs.
11. Move required clocks to Healer, remove the corresponding SCW schedules, and preserve all required checks.
12. Enable SCW in the Healer target registry only after a controlled manual dispatch succeeds.

## Pending validation

- Confirm whether `OPENAI_API_KEY` and `GH_STEGVERSE_AI_TOKEN` exist and have the intended least-privilege scopes. Never print either secret.
- Confirm the expanded AI review can create its state/docs outputs and persist them on `main`.
- Confirm any direct-to-main auto-fix has deterministic validation, rollback metadata, and an auditable pre/post state record.
- Confirm Healer can dispatch the selected SCW entrypoint using `HEALER_GH_TOKEN`.
- Confirm SCW contains zero unauthorized schedules after migration.

## Permitted continuation scope

The successor may inspect, validate, and repair SCW workflow automation; create state-engine tracking artifacts; implement deterministic low-risk workflow fixes; adapt an event-driven Healer entrypoint; and migrate required schedules to Healer. High-risk deployment, secret, release, or cross-repository mutations require explicit policy/authority checks before direct commit.

## Remaining installation targets

Within `StegVerse-Labs/SCW`:

- Durable AI-review output generation and commit path.
- State Engine pre/post mutation tracking.
- Controlled single-writer intent/apply architecture.
- AI-review escalation for quarantined workflows.
- Verified event-driven Healer dispatch entrypoint.
- Schedule-free retained uptime and orchestration logic.

Future ecosystem destinations, after SCW stabilization:

- StegCore state/authority integration.
- TokenVault permission and provenance integration.
- Patent-research/writer entity.
- Biz-development/funding entity.
- StegTalk and other product module workers.

## Archival trigger

This handoff is the authoritative continuation source. Future work must proceed from this file, repository history, Actions logs, Healer registry state, and created issues/receipts; conversation context is not required after the listed scheduler migration findings are preserved here.
