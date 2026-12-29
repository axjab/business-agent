# business-agent development backlog

System development work only. Company tasks live in `$BIZ_DATA_DIR/operations/tasks/`.

## Checkpoint

- **2026-12-29:** Audit remediation applied: OS UID/passwd identity (no environment trust), bound
  adapter snapshots + hash, contact consent/DNC/target rechecks, separate verify_command and
  uncertain-execution retry block, sandbox-run (bwrap) with read-only protected data paths and
  sandbox approval blocks, model routing gateway with data-class policy + egress ledger, usage
  default current month, first-customer/product-discovery/customer-success modes, paid pilot
  records and funnel report, workforce-scheduling skill, remediation spec. Next: model-judged
  evaluation baseline, real external adapters, multi-founder hub deployment, scheduled runs.

## Done

- [x] Repository contracts: `AGENTS.md`, `SPEC.md`, `_meta/entities.json`, `_shared/` policies.
- [x] Deterministic scripts: doctor, init-check, init-data, validate, index, search, status,
      new-record, append-ledger, propose/approve/execute-action, fetch-source, cite-check,
      finance-summary, snapshot, restore-check, promote-capability, usage.
- [x] Private data-root scaffold and templates; local git snapshots with restore validation.
- [x] Mode contracts: intake-plan, research, customer-discovery, pipeline-review, draft-outreach,
      weekly-review, finance-check, build-capability, improve, change, recover.
- [x] Skills: canada-business, evidence-and-citations, unit-economics, customer-interviews.
- [x] Runtime adapters docs and SessionStart hook; justfile command center; offline tests.
- [x] Independent review hardening (approval TTY/OS identity, proposal-gated promotion, validation
      of citations/references, raw binary sources, snapshot validation, journal, test gaps closed).
- [x] Audit remediation: UID/passwd approval identity, adapter binding/verification/idempotency,
      contact rechecks, sandbox runner + doctor flag, model egress gateway, usage month default,
      first-customer/product/customer-success workflows, pilot records, funnel report, workforce
      scheduling skill, remediation and acceptance spec.

## Next (ordered)

1. **Model-judged golden evaluation** — representative cases and rubrics for research, strategy,
   outreach, prospect qualification, pricing, interview synthesis, finance; independent reviewer
   protocol; record baseline scores in `evals/`. Deterministic tests cover mechanics/security only.
2. **Real workflow rehearsal** — ingest the 44-page business plan when supplied; run
   `modes/first-customer/` with real founders to test segment → paid pilot; fix context/instruction
   issues found.
3. **Multi-founder hub** — deploy data root on self-hosted Linux host, dedicated non-approver runtime
   user in `bin/sandbox-run`, numeric UID approvers, WireGuard/SSH, concurrent write test, offsite
   encrypted backup + passphrase custody. Verify `just doctor-sandbox` inside deployment.
4. **Scheduled internal runs** — systemd timers for weekly review reminders / source checks that
   only create reports or pending Action Requests; usage budget enforcement.
5. **External adapters** — concrete email/calendar/CRM integrations with OAuth, provider
   idempotency using `BIZ_IDEMPOTENCY_KEY`, real `verify_command` against provider API; approval
   receipts verified end to end. Configure runtime through `bin/model-gateway`.
6. **Canada knowledge deepening** — jurisdiction checklists, provincial source maps, grant and
   program verification routine; professional-review templates.
7. **Optional** — local model tier behind `bin/model-gateway`, vector retrieval only if search
   measurably fails, optional web UI/approval front end.

## Rules for development

- Follow `SPEC.md` and `modes/build-capability/CONTEXT.md`.
- No company data in this repository; use temporary fixtures for tests.
- Run `just test` and `just check` after changes; record evaluation results with the proposal.
- Core rules, policies, approval logic and permissions change only with founder approval.
