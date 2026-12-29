# Finance check: unit economics, actuals and runway

One job: summarize current financial records with deterministic calculations and flag questions for
the company's accountant or tax professional.

## Inputs
- Working (this run): the founder's question and period.
- Working (this run): `$BIZ_DATA_DIR/finance/actuals/*.csv`,
  `$BIZ_DATA_DIR/finance/assumptions/*.json`, `$BIZ_DATA_DIR/profile/company.md`.
- Reference (every run): `_shared/operating-principles.md`, `skills/unit-economics/SKILL.md`,
  `_templates/outputs/finance-check.md`.

Do NOT load: customer interview transcripts or unrelated knowledge notes.

## Process
1. Run `bin/finance-summary --json` to compute income, expenses, net, monthly totals and runway from
   the actual CSV files. Never hand-compute a number that the script reports.
2. If the founder asks for unit economics, compute only from explicit assumptions and actuals:
   revenue, gross margin, CAC, LTV, payback, churn, burn and runway. Show formulas, currency (CAD)
   and source fields. Label estimates as estimates.
3. Compare actual results with the assumptions file; flag contradictions or missing data as `OPEN:`.
4. Write the summary to `$BIZ_DATA_DIR/outputs/YYYY/MM-DD-finance-check.md` following the template.
5. Flag tax, accounting, payroll and SR&ED matters for professional review; never give tax advice.
6. Append one activity line with `bin/journal "finance check <date>"`.

## Outputs
- `$BIZ_DATA_DIR/outputs/YYYY/MM-DD-finance-check.md`.

## Check
Run `just check`. Every number matches `bin/finance-summary --json` or a named assumption field;
assumptions are labelled; no fabricated benchmarks or tax conclusions.
