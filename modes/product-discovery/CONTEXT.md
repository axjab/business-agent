# Product discovery: turn validated problems into requirements and measured outcomes

One job: connect customer evidence to a scoped product requirement, MVP decision, release and
measured customer outcome. Avoid building speculative features.

## Inputs
- Working (this run): validated `interview`, `hypothesis`, `pilot`, `requirement` records;
  `$BIZ_DATA_DIR/product/` records; current `outputs/` or release notes.
- Reference (every run): `_shared/operating-principles.md`, `_shared/evidence-policy.md`,
  `skills/workforce-scheduling/SKILL.md`, `skills/customer-interviews/SKILL.md`.

Do NOT load: raw transcripts not linked to the problem, unrelated customer data, or finance records.

## Process
1. **Problem and evidence.** State the customer problem, who has it and the evidence (interview,
   pilot, workaround, cost). Link at least one source record. If evidence is only an opinion, mark it
   `proposed`/hypothesis, not a validated requirement.
2. **Requirement.** Create or update a `requirement` record (`bin/new-record requirement`) with
   problem, user, acceptance criteria, measurable outcome, constraints and linked evidence. Move it
   `proposed → validated` only when customer evidence supports it.
3. **Prioritize and scope MVP.** Compare options including doing nothing. Rank by impact on paying
   customers/retention, evidence strength, effort and risk. Define the smallest deliverable that
   tests the valued outcome; record the scope decision (use a `decision` when significant).
4. **Delivery plan.** Write a short spec/roadmap note under `$BIZ_DATA_DIR/product/specs/` or
   `outputs/YYYY/` with requirement IDs, acceptance criteria, owner, risks and release criteria.
   Track execution as `task` records; mark requirement `building` when work starts.
5. **Release and measure.** When shipped, update the requirement to `shipped`, record the change and
   the measurement plan (pilot metric, feedback, adoption). Link the `pilot` or `interview` used to
   evaluate it; record whether the promised customer outcome improved.
6. **Feedback and retention.** Capture feedback as feedback notes/records; convert repeated unmet
   needs into new requirements or hypotheses; flag features lacking evidence for rejection.

## Outputs
- `requirement` records and linked `task`/`decision` records.
- Spec/roadmap/release note under `$BIZ_DATA_DIR/product/` or `outputs/YYYY/`.
- Updated pilot/customer evidence links.

## Check
Run `just check`. Every validated requirement links to customer evidence; every shipped item has an
acceptance criteria and outcome measurement plan; no unsourced market claims; no external action
without approval.
