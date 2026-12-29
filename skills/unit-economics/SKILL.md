---
name: unit-economics
description: Use when analyzing pricing, margins, recurring revenue, CAC, LTV, payback, churn, burn or runway. Requires explicit assumptions, deterministic actuals from finance records and CAD currency labeling.
---

# Unit economics and financial reasoning

## Rules

- Use actual company data from `$BIZ_DATA_DIR/finance/` or explicit founder assumptions. Never
  invent benchmarks or industry averages; if referencing an external benchmark, cite a source and
  label it secondary.
- Label the currency. The company reports in CAD; convert with a stated date and rate if needed.
- Show formulas and inputs so a founder can check the arithmetic.
- Distinguish recurring revenue (MRR/ARR) from one-time revenue, bookings from collected cash, gross
  revenue from net revenue, and revenue from profit.
- Run `bin/finance-summary --json` for actual income, expenses, net and runway. Do not hand-compute
  numbers that script reports.

## Definitions

- **MRR** = sum of normalized monthly recurring subscription revenue (exclude one-time fees and
  pass-through taxes). **ARR** = MRR × 12.
- **Gross margin** = (revenue − direct cost of delivery) / revenue. Direct costs include hosting,
  inference cost directly tied to serving customers, and delivery labour if stated as a cost of
  goods; show what was included.
- **CAC** = sales and marketing spend over a period / new paying customers acquired in that period.
  State whether founder time is included; if excluded, say so.
- **Gross revenue retention** = retained recurring revenue at period end from existing customers /
  starting recurring revenue (exclude expansion). **Net revenue retention** includes expansion.
- **Logo churn** = customers lost in a period / customers at start of period.
- **LTV** = (average monthly revenue per customer × gross margin %) / monthly churn rate. If churn is
  zero or unknown, do not fabricate an infinite LTV; label `OPEN:` and show payback instead.
- **CAC payback (months)** = CAC / (monthly revenue per customer × gross margin %).
- **Runway (months)** = starting cash / average monthly net burn. If burn is zero or negative, say
  runway is not applicable and show the cash position.
- **Break-even units** = fixed monthly costs / contribution margin per unit.

## Method

1. State the question and period.
2. List inputs, their source (record/file path) and whether each is actual, estimate or assumption.
3. Compute with a script or show the arithmetic step by step.
4. Run sensitivity cases for the two assumptions that matter most (e.g., churn and price).
5. Flag tax, accounting, payroll and SR&ED questions for the company's accountant or tax adviser.
6. State what evidence would change the conclusion.
