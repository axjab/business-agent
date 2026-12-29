# First customer: run the revenue motion from segment to paid pilot

One job: move a narrowly defined segment through qualification, conversations, pain validation, a
paid pilot offer, payment and measured delivery. Output is evidence and paying customers, not activity.

## Inputs
- Working (this run): founder request, `$BIZ_DATA_DIR/profile/company.md`,
  `$BIZ_DATA_DIR/strategy/hypotheses/`, `$BIZ_DATA_DIR/customers/`, `$BIZ_DATA_DIR/finance/actuals/`.
- Reference (every run): `_shared/operating-principles.md`, `_shared/evidence-policy.md`,
  `skills/customer-interviews/SKILL.md`, `skills/workforce-scheduling/SKILL.md`,
  `skills/canada-business/SKILL.md`.
- Current funnel: `just funnel` or `bin/funnel-report --json`.

Do NOT load: archived records, unrelated interviews, or the whole knowledge store.

## Process
1. **Segment and buyer.** Name one narrow initial segment, the problem trigger, the economic buyer
   and the operational pain. Record or update a `hypothesis` and, when chosen, a `decision`.
   Challenge broad segments such as "all businesses".
2. **Qualify prospects.** Create/update `account` and `contact` records with fit criteria, buyer role,
   email, consent basis and do-not-contact status. Track the opportunity as `new` or `discovery`.
   Skip any contact marked do-not-contact. Prefer a small list of qualified accounts over volume.
3. **Conversations.** Use `modes/customer-discovery/` to design interviews or synthesize notes. Record
   each completed conversation as an `interview` linked to account/contact and hypotheses.
4. **Validate pain and willingness to pay.** Require behaviour and commercial evidence: current
   workaround, spend, frequency, impact, decision process, trial intent. Mark a hypothesis
   `validated` only on real evidence; otherwise leave `testing` or `refuted`. Record kill criteria.
5. **Paid pilot offer.** For qualified opportunities, create a `pilot` record (`bin/new-record pilot`)
   with offer scope, price in CAD, payment status, start/end dates, baseline, success metric and
   target result. Move the opportunity to `proposal` or `negotiation`. Use an `experiment` if the
   offer or price needs a test.
6. **Payment and approval gate.** Prepare any external communication with `modes/draft-outreach/`
   and an Action Request. Never send directly. When payment is received, record it in
   `finance/actuals/` and update the pilot to `paid` with payment status, paid date and receipt
   reference. Keep payment evidence in the record.
7. **Deliver measurable value.** Track baseline vs target outcome. Update the pilot to `active`,
   then `completed`, `converted` or `lost`, with measured outcome and renewal/expansion decision.
   Feed validated problems into `modes/product-discovery/`.
8. **Report the bottleneck.** Run `just funnel`; report conversion counts and the single next
   bottleneck (too few qualified prospects, weak pain, no willingness to pay, pilot not converting,
   delivery not proving value). Recommend the next experiment; stop or pivot when evidence warrants.

## Outputs
- `account`, `contact`, `opportunity`, `interview`, `hypothesis`, `pilot`, optional `experiment`
  records under `$BIZ_DATA_DIR/customers/` and `$BIZ_DATA_DIR/strategy/`.
- A short funnel update under `$BIZ_DATA_DIR/outputs/YYYY/` when requested.
- Pending Action Requests for outreach; never sent by this mode.

## Check
Run `just funnel` and `just check`. Every paid pilot has price, payment date and evidence; every
contact used for outreach is not do-not-contact and has consent basis; no external message was sent
without approval; every claim is labelled or cited; the next action advances a revenue hypothesis.
