# business-agent development backlog

System development work only. Company tasks live in `$BIZ_DATA_DIR/operations/tasks/`.

## Checkpoint

- **2026-12-28:** Foundation implemented (M1/M2 scripts, modes, skills, data-root scaffold, tests).
  Independent review hardening applied: OS-identity + TTY approvals, approved-proposal promotion,
  raw-byte source snapshots, citation/reference validation, stale-index rebuild, archive ID
  continuity, snapshot validation, journal helper, richer failure audits. Next focus: runtime
  evaluation with a real model, then multi-founder hub and external adapters.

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

## Next (ordered)

1. **Model-judged golden evaluation** — representative cases and rubrics for research, strategy,
   outreach; independent reviewer protocol; record baseline scores in `evals/`.
2. **Real workflow rehearsal** — run `modes/research/` and a revenue review with the chosen runtime
   on real (or synthetic) data; fix context budget and instruction ambiguities found.
3. **Multi-founder hub** — deploy data root on self-hosted Linux host, OS users/group, WireGuard/SSH,
   actor mapping, concurrent write test, offsite encrypted backup + passphrase custody.
4. **Scheduled internal runs** — systemd timers for weekly review reminders / source checks that
   only create reports or pending Action Requests; usage budget enforcement.
5. **External adapters** — email/calendar/CRM integrations behind approved adapters with OAuth and
   idempotency; approval receipts verified end to end.
6. **Canada knowledge deepening** — jurisdiction checklists, provincial source maps, grant and
   program verification routine; professional-review templates.
7. **Optional** — local model tier for confidential extraction, vector retrieval only if search
   measurably fails, optional web UI/approval front end.

## Rules for development

- Follow `SPEC.md` and `modes/build-capability/CONTEXT.md`.
- No company data in this repository; use temporary fixtures for tests.
- Run `just test` and `just check` after changes; record evaluation results with the proposal.
- Core rules, policies, approval logic and permissions change only with founder approval.
