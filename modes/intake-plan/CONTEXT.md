# Intake plan: import and critically review a business plan

One job: turn a supplied plan into a versioned source copy, a company profile update, evidence-backed
hypotheses and open questions. The plan is an important source document, not an unquestioned authority.

## Inputs
- Working (this run): the supplied plan file (from the conversation or `$BIZ_DATA_DIR/inbox/`).
- Working (this run): `$BIZ_DATA_DIR/profile/company.md`, `$BIZ_DATA_DIR/config/policy.json`.
- Reference (every run): `_shared/operating-principles.md`, `_shared/evidence-policy.md`.

Do NOT load: the whole data root, unrelated customer records, or old plans unless comparing versions.

## Process
1. If no plan path exists, stop and ask for it. Do not reconstruct the plan from memory.
2. Copy the plan unchanged into `$BIZ_DATA_DIR/strategy/business-plan/vNNN/` (next version number,
   start at `v001`). Keep the original filename; extract text to `source.md` if it is a PDF/office
   file, and write `$BIZ_DATA_DIR/strategy/business-plan/current.md` pointing to the version.
3. Update `$BIZ_DATA_DIR/profile/company.md` only with facts the plan or a founder states: identity,
   jurisdiction, stage, what is being built, current priorities, constraints. Mark unknowns `OPEN:`.
4. Extract major claims and classify them using `_shared/evidence-policy.md` (verified fact, primary
   evidence, secondary claim, founder-provided, assumption, hypothesis, unknown). Record each
   testable claim as a hypothesis with `bin/new-record hypothesis --title "..." --body "..."`.
5. Produce `$BIZ_DATA_DIR/strategy/business-plan/vNNN/review.md` covering: summary, revenue thesis,
   target segments, competitive claims, pricing, regulatory/tax/employment/privacy issues, cash and
   funding needs, contradictions, assumptions to test, and a recommendation on the next validation
   step. Flag legal, tax and accounting items for professional review.
6. Append one activity line with `bin/journal "business plan intake vNNN"`.
7. Reply with the version path, key findings, hypotheses created, and the top three unknowns.

## Outputs
- `$BIZ_DATA_DIR/strategy/business-plan/vNNN/` source copy.
- `$BIZ_DATA_DIR/strategy/business-plan/current.md` pointer.
- `$BIZ_DATA_DIR/strategy/business-plan/vNNN/review.md`.
- Updated `$BIZ_DATA_DIR/profile/company.md` and `hypothesis` records.

## Check
Run `just check`. Every major claim in `review.md` is labelled or linked to a record/source; no
legal, tax or accounting conclusion is presented as professional advice; unknowns are `OPEN:`.
