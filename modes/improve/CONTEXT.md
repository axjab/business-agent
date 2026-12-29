# Improve: turn corrections, failures and outcomes into proposals

One job: find recurring weaknesses from evidence and produce improvement proposals for founder
review. This mode never edits active rules or skills by itself.

## Inputs
- Working (this run): review period (default: last 30 days).
- Working: `$BIZ_DATA_DIR/log/corrections.jsonl`, `$BIZ_DATA_DIR/log/audit.jsonl`,
  `$BIZ_DATA_DIR/actions/`, `$BIZ_DATA_DIR/strategy/experiments/`,
  `$BIZ_DATA_DIR/customers/pipeline/`, `$BIZ_DATA_DIR/outputs/`, existing `$BIZ_DATA_DIR/proposals/`.
- Reference (every run): `_shared/approval-policy.md`, `_shared/operating-principles.md`,
  `SPEC.md`.

Do NOT load: raw interview transcripts or full source snapshots unless a specific finding needs one.

## Process
1. Review corrections, failed or unverified actions, experiment outcomes, lost opportunities and
   founder feedback. Count occurrences; do not generalize from one anecdote.
2. Separate the six mechanisms: knowledge gap, personalization/preference, outcome learning,
   workflow improvement, capability gap, system change.
3. For each repeated issue, create a proposal with
   `bin/new-record proposal --title "..." --field kind="workflow" --body "..."` (allowed kinds:
   capability, workflow, knowledge, policy, system). Include evidence (counts and record IDs),
   expected benefit, test cases, risks and rollback.
4. Check existing proposals to avoid duplicates; keep rejected proposals rejected unless new
   evidence is provided.
5. Do not change active modes, skills, scripts, policies or data schemas in this mode. On approval,
   implement through `modes/build-capability/` or `modes/change/`.
6. Append one activity line with `bin/journal "improvement review <date>"`.
7. Reply with the ranked proposals and the founder decision needed.

## Outputs
- `$BIZ_DATA_DIR/proposals/P-NNNN-<slug>.md`.

## Check
Run `just check`. Every proposal cites evidence; no active rules changed; no duplicate proposal.
