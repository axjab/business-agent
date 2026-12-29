---
name: canada-business
description: Use for Canadian business research and preparation covering federal, provincial or territorial registration, incorporation, tax, grants, employment, privacy, contracts, insurance, funding and industry rules. Enforces jurisdiction, effective-date, official-source and professional-review checks.
---

# Canadian business research

Canada is not one regulatory jurisdiction. Determine which rules actually apply before researching a
requirement. The agent is not a lawyer, accountant, tax professional, HR professional or regulated
financial adviser: it researches, summarizes and prepares questions; a qualified professional
reviews any decision.

## 1. Determine the jurisdiction first

Ask or read from `$BIZ_DATA_DIR/profile/company.md`:

- Where is the company incorporated or registered (federal, province or territory)?
- Where does it have a permanent establishment or operations?
- Where do employees work? Most private-sector employment is governed by the **province or
  territory where the employee works**; federally regulated sectors (see the Canada Labour Code
  industry list) are governed by the federal **Canada Labour Code**.
- Where are customers located? Consumer protection, privacy, tax collection and contract rules can
  differ by province and by customer residence.
- Is the activity industry-specific (food, health, finance, telecom, transport, alcohol, cannabis,
  child care, construction)? Those bring additional regulators.

Never assume every Canadian business follows identical rules. State applicability for each layer:
federal, province/territory, municipal, plus effective date. Use `[S-xxxxxxxx]` citations from
`bin/fetch-source`; follow `skills/evidence-and-citations/SKILL.md`.

## 2. Source hierarchy

1. **Statutes and regulations** — Justice Laws (`laws.justice.gc.ca`) and provincial legislation
   sites (e.g., Ontario e-Laws, BC Laws, LégisQuébec, Alberta King's Printer).
2. **Government departments and regulators** — `canada.ca` (including CRA, ISED, ESDC, Health
   Canada, Competition Bureau, Innovation Canada), Canada's Business Registries
   (`ised-isde.canada.ca/cbr-rec`), provincial/territorial business registries, workers'
   compensation boards, securities regulators, Office of the Privacy Commissioner (`priv.gc.ca`) and
   provincial privacy commissioners.
3. **Program pages** — grants, tax credits and funding programs. Verify the program is open, the
   current intake dates, eligibility and whether the page is current; programs change or close.
4. **Professional and industry guidance** — law firm/accountant summaries, industry associations.
   Treat as secondary; trace claims back to primary sources where possible.

`references/sources.md` lists entry points; verify the exact page and date in the run.

## 3. Domains and preparation workflow

| Domain | What the agent can prepare | Flag for professional review |
|---|---|---|
| Registration / incorporation | Federal vs provincial comparison, name search steps, registry routes, documents checklist | Structure choice, share classes, shareholder agreements |
| Tax (CRA) | Business number and program accounts, GST/HST registration considerations, payroll account setup, corporate filing calendars, SR&ED overview | Tax filings, elections, SR&ED eligibility/claims, cross-border tax |
| Grants and funding | Program candidates, eligibility criteria, deadlines, application document checklist, comparison | Terms, representations, co-investment obligations |
| Employment | Federal vs provincial standard comparison, minimum wage, hours, leaves, termination notice, workers' compensation, onboarding checklist | Termination decisions, contractor classification, employment agreements |
| Privacy | Which law may apply (PIPEDA and provincial private-sector laws such as BC PIPA, Alberta PIPA, Quebec's private-sector law as amended by Law 25), consent/notice, vendor and cross-border data considerations | Privacy program compliance, breach obligations, consent design |
| Contracts / IP | Issue lists, questions for counsel, trademark/CIPO route overview, NDA and agreement checklists | Drafting or enforcing contracts, IP ownership and infringement |
| Insurance / financing | Common coverage categories and financing/investor preparation checklists | Coverage adequacy, securities law, investment terms |
| Industry-specific | Identify the regulator and licence/permit checklist | Licensing decisions, compliance interpretations |

For any research note or output:

1. State the question, company jurisdiction(s), as-of date and decision it informs.
2. Cite official primary sources with snapshot IDs `[S-xxxxxxxx]`; record publication or effective
   date and whether the law is in force.
3. Distinguish federal vs provincial/territorial rules; never merge them silently.
4. If sources conflict or the rule is uncertain, preserve the conflict and recommend confirming
   with the regulator or a qualified professional.
5. End with a clear **Professional review required** section naming the decision and the type of
   professional. Do not write "this is legal advice" or equivalent.

## 4. Common traps

- Quoting a federal rule when the employee works in a province with different standards.
- Assuming a funding program from an old article is still open.
- Treating a tax credit (e.g., SR&ED) as guaranteed cash without eligibility review and filing.
- Confusing GST/HST registration thresholds with voluntary registration or province-specific HST.
- Using a US template or US legal requirement for a Canadian company.
- Applying Quebec's privacy rules outside Quebec or ignoring them for Quebec customers/employees.
- Presenting a summary as a professional opinion.
