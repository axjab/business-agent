# Pipeline review: rank opportunities and decide the next sales action

One job: read the current customer pipeline freshly and return a ranked set of next actions. Changes
nothing except an optional report.

## Inputs
- Working (this run): the founder's question and any time limit.
- Working (this run): current `$BIZ_DATA_DIR/customers/pipeline/*.md`,
  `$BIZ_DATA_DIR/customers/accounts/*.md`, `$BIZ_DATA_DIR/customers/contacts/*.md`,
  `$BIZ_DATA_DIR/profile/company.md`.
- Reference (every run): `_shared/operating-principles.md`, `_shared/evidence-policy.md`,
  `_templates/outputs/pipeline-review.md`.

Do NOT load: the whole data root, unrelated interviews, or finance records.

## Process
1. Read current opportunity, account and contact records in this run (use `just search`/direct reads).
   Never answer from an earlier listing.
2. For each active opportunity, check: evidence of a real problem, evidence of willingness to pay,
   stage, value, age in stage, next action and due date, contact consent/do-not-contact flag.
3. Rank by near-term revenue probability and evidence quality, not volume of activity. Flag stalled
   deals, missing evidence, duplicates, and contacts that must not be contacted.
4. Recommend the top 3 next actions with owner, specific step and measurable outcome. Include any
   expired or pending Action Requests that need founder attention.
5. Optionally write the review to `$BIZ_DATA_DIR/outputs/YYYY/MM-DD-pipeline-review.md` following
   `_templates/outputs/pipeline-review.md`. Do not change opportunity records unless asked.

## Outputs
- Reply with the ranked list and anomalies.
- Optional report under `$BIZ_DATA_DIR/outputs/YYYY/`.

## Check
Run `just check` after writing a report. Every listed opportunity ID exists in a record read this
run; no record was modified; no external action was created or executed.
