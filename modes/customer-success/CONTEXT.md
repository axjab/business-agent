# Customer success: prove value, renew and learn from churn

One job: make delivered value visible, drive renewal/expansion and turn outcomes into product and
acquisition lessons.

## Inputs
- Working (this run): `$BIZ_DATA_DIR/customers/pilots/`, `customers/accounts/`,
  `customers/interviews/`, `customers/feedback/`, `product/requirements/`, `finance/actuals/`.
- Reference (every run): `_shared/operating-principles.md`, `skills/unit-economics/SKILL.md`,
  `skills/workforce-scheduling/SKILL.md`.

Do NOT load: unrelated accounts, full source archive, or all transcripts.

## Process
1. **Success plan.** For each active or completed pilot/customer, verify the promised success metric,
   baseline, target and measurement method are recorded. If missing, mark `OPEN:` and fix the record
   before claiming value.
2. **Measure delivered value.** Compare observed outcome with baseline/target using evidence from
   records; label estimates. Record the outcome in the `pilot` and link supporting evidence.
3. **Renewal, conversion and expansion.** Decide the next commercial step: convert pilot to paid
   recurring plan, renew, expand scope, pause or end. Record `renewal_decision` and a dated next
   action/opportunity. Any offer or follow-up uses `modes/draft-outreach/` and Action Requests.
4. **Feedback and churn.** Record why a customer renewed, expanded, churned or lost. Distinguish
   product gaps, price, delivery, fit and external causes. Create linked `requirement` or
   `hypothesis` records; avoid blame without evidence.
5. **Retention economics.** When asked, compute retention/churn/unit economics using
   `skills/unit-economics/SKILL.md` and actuals; flag missing data as unknown.
6. **Learn.** Summarize one repeated lesson and propose a workflow/product improvement through
   `modes/improve/` if warranted.

## Outputs
- Updated `pilot`/`account` records with outcomes and renewal decisions.
- Feedback notes; linked `requirement`/`hypothesis` records.
- Optional renewal/churn report under `$BIZ_DATA_DIR/outputs/YYYY/`.

## Check
Run `just check` and `just funnel`. Outcomes are measured against recorded baseline/target; renewal
decisions are dated; no external communication was sent without approval; assumptions are labelled.
