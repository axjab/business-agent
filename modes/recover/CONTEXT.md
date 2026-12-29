# Recover: orient after a cold start or interruption

One job: reconstruct where the company and agent left off from disk and report the next step. Read
only; make no changes.

## Inputs
- Working (this run): `$BIZ_DATA_DIR/checkpoint.md` (if present), latest
  `$BIZ_DATA_DIR/log/journal/*.md`, `$BIZ_DATA_DIR/log/audit.jsonl`, `$BIZ_DATA_DIR/actions/`.
- Commands: `just doctor`, `just status`.

Do NOT load: the whole data root or old session transcripts. Runtime conversation history is not
authoritative.

## Process
1. Run `just doctor` and `just status` (read-only).
2. Read `checkpoint.md` and the latest journal entry. Read recent audit entries only as needed.
3. Inspect Action Requests:
   - `pending`: report what is awaiting founders.
   - `approved`: report that it awaits `bin/execute-action`; do not execute it here.
   - `executed`: confirm a receipt exists.
   - anything uncertain: say so and recommend reconciling external state before retry.
4. Check for missing files, validator failures, or a missing search index. Report commands to repair
   (`just check`, `just index`, `just restore-check`) instead of running destructive repairs.
5. Reply with: current stage/priority, what happened last, blockers, pending approvals, and the next
   concrete action.

## Outputs
- A reply only. No file changes, no action execution, no model calls beyond this reasoning.

## Check
Run `just status` if needed. Confirm in the reply that no writes or external actions were made and
that every claim came from a file read in this run.
