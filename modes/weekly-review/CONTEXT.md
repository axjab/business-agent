# Weekly review: progress, pipeline, risks and next revenue actions

One job: produce the weekly operating review from current records and save it.

## Inputs
- Working (this run): the week being reviewed (default: current week).
- Working (this run): `$BIZ_DATA_DIR/profile/company.md`,
  `$BIZ_DATA_DIR/operations/objectives/`, `$BIZ_DATA_DIR/operations/tasks/`,
  `$BIZ_DATA_DIR/customers/pipeline/`, `$BIZ_DATA_DIR/customers/pilots/`,
  `$BIZ_DATA_DIR/strategy/experiments/`, `$BIZ_DATA_DIR/strategy/decisions/`,
  `$BIZ_DATA_DIR/actions/`, `$BIZ_DATA_DIR/log/corrections.jsonl`, `bin/funnel-report`.
- Reference (every run): `_shared/operating-principles.md`, `_templates/outputs/weekly-review.md`.

Do NOT load: old reviews, the whole knowledge store, or archived records unless comparing.

## Process
1. Read the current records fresh (search then read). Do not restate stale memory as fact.
2. Run `bin/funnel-report --json` and include funnel movement: accounts, interviews, paid pilots,
   conversion and the bottleneck.
3. Summarize: last week's outcomes against objectives; pipeline movement; experiments due or
   finished and what they proved; cash/runway alerts from `finance/` only if asked; blockers; pending
   or approved Action Requests; corrections from the founder.
4. Identify the top three next actions that most improve revenue evidence or paying customers. Tie
   each to a record ID, owner and a measurable next step.
5. Write the review to `$BIZ_DATA_DIR/outputs/YYYY/MM-DD-weekly-review.md` following the template.
6. Update `$BIZ_DATA_DIR/checkpoint.md` with where work stands and what comes next.
7. Append one activity line with `bin/journal "weekly review <path>"`.
8. Reply with the top decisions needed from founders.

## Outputs
- `$BIZ_DATA_DIR/outputs/YYYY/MM-DD-weekly-review.md`.
- Updated `$BIZ_DATA_DIR/checkpoint.md`.

## Check
Run `just check`. Every metric or item cites an existing record ID/path; no external action was
created or executed; no invented progress or revenue.
