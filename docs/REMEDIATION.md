# Audit remediation specification and acceptance record

Response to the business-agent audit dated 2026-12-29. The architecture stays as recommended; this
document records the security fixes, the first-paying-customer capability, and the acceptance tests
for each finding. Items marked **deployment requirement** cannot be proven by the repository alone;
they require the stated host/runtime configuration.

## 1. Security and trust fixes

### P0 — Approval identity spoofing (fixed)

- **Finding:** `bizlib.os_user()` used `getpass.getuser()`, which can read `USER`/`LOGNAME`.
- **Fix:** `bin/bizlib.py` uses `os.geteuid()` and resolves the account through `pwd.getpwuid()`;
  `approver_allowed()` matches numeric UIDs (preferred in policy) or passwd-resolved usernames.
  Approval records include `approver_uid`; duplicate and two-person checks use UID keys. Approval
  and capability promotion reject environment-derived identities and refuse when
  `BIZ_SANDBOXED=1`.
- **Acceptance tests:** `test_os_identity_ignores_environment_spoofing` (sets `USER`/`LOGNAME` to a
  non-approver and verifies exit 2; then numeric allowed UID succeeds and records `approver_uid`),
  `test_action_requires_tty_approval_and_verified_adapter`,
  `test_two_person_spend_and_purchase_threshold`,
  `test_promote_capability_requires_approved_proposal_and_tty`.
- **Deployment:** policy `approvers` must list founder numeric UIDs (`id -u`); runtime runs as a
  separate non-approver OS account.

### P1 — Runtime isolation (fixed + deployment requirement)

- **Finding:** no sandbox implementation; agent inherited host OS permissions.
- **Fix:** `bin/sandbox-run` runs a command under bubblewrap with `--unshare-all` (network unshared
  unless `--allow-network`), system directories read-only, repository read-only by default
  (`--repo-rw` opt-in), data root read-write with `config/`, `actions/approved|executed|rejected/`
  remounted read-only, writable runtime home under `local/runtime-home`, and `BIZ_SANDBOXED=1`.
  `just doctor-sandbox` (or `bin/doctor --require-sandbox`) fails outside the sandbox. Approval,
  execution and promotion refuse
  inside the sandbox.
- **Acceptance tests:** `test_sandbox_run_blocks_config_write_and_approval` (verifies printed mounts,
  sandboxed run reports `BIZ_SANDBOXED=1`, config write is denied, approval refuses). Production
  deployment must use a dedicated non-approver OS user and real bwrap-capable host.
- **Residual:** nested environments without user-namespace/proc permissions may fail to launch
  bwrap; that is a host deployment blocker, not a bypass. Do not fall back to unsandboxed runtime
  for real company data.

### P1 — Data egress policy (implemented gateway + deployment requirement)

- **Finding:** data classes described only in config; no technical interception of model requests.
- **Fix:** `bin/model-gateway` is a local loopback OpenAI-compatible proxy. Runtime base URLs use
  `/<data_class>/v1` (e.g., `/public/v1`); requests without a class or unknown classes are denied.
  `public`/`internal` route to `BIZ_GATEWAY_REMOTE_URL` when policy allows; `confidential`/`restricted`
  require a loopback `BIZ_GATEWAY_LOCAL_URL`, and `restricted` never routes remotely. Every intent
  and response is appended to `log/egress.jsonl` before/after forwarding (no content); logging
  failure refuses the request.
- **Acceptance test:** `test_model_gateway_routing_policy` checks public→remote, confidential→local,
  restricted→local, non-loopback local denied, unknown class denied. Also check manually:
  `python3 bin/model-gateway --check restricted`.
- **Deployment requirement:** configure the runtime provider base URL to the gateway; direct
  provider configuration bypasses the gateway and must be prohibited. Class-prefixed routing assigns
  data class at the runtime boundary; do not send mixed-class content to a lower-class endpoint.

### P1 — Action approval binding, contact consent and execution integrity (fixed)

- **Finding:** approval did not bind adapter command/version; contact DNC not rechecked; no
  idempotency/verification.
- **Fix:**
  - `propose-action` requires a complete adapter (`command` + `verify_command`), snapshots it, and
    includes `adapter_sha256` in the action digest.
  - `approve-action` and `execute-action` refuse if the adapter snapshot or current
    `config/adapters.json` hash differs from the approved action.
  - `validate_contact_guard` runs at proposal, approval and execution: contact must exist, not be
    `do_not_contact`; for `send_email` contact needs `email` and `consent_basis` and target must
    match contact email. Non-email actions with a contact target must also match email if both exist.
  - Execution passes `BIZ_IDEMPOTENCY_KEY=<action id>`; requires adapter JSON
    `{"verified": true, "external_id": "..."}` and a separate `verify_command` returning
    `verified: true` with matching `external_id`. Timeouts, failures after starting, invalid output
    or failed verification mark `execution_state: uncertain` and block retry; receipts include
    adapter hash, external ID and verification output.
  - `validate` checks action adapter snapshot/hash, receipt external ID and adapter hash, approvals
    against policy UIDs/names and current adapter presence for non-executed actions.
- **Acceptance tests:** `test_action_adapter_and_contact_binding_rechecked`,
  `test_action_requires_contact_consent_and_matching_target`,
  `test_action_requires_tty_approval_and_verified_adapter`,
  `test_execution_uncertain_blocks_retry`,
  `test_verification_failure_blocks_execution`,
  `test_adapter_failure_is_audited_and_action_stays_approved`.
- **Deployment requirement:** adapters must use `BIZ_IDEMPOTENCY_KEY` with the provider/API
  idempotency mechanism and implement `verify_command` by querying actual external state (e.g.,
  provider message ID/status), not by returning a constant.

## 2. Commercial capability fixes

### Usage report default period (fixed)

`bin/usage` now defaults to the current UTC calendar month before comparing with
`monthly_budget_cad`; `--month YYYY-MM` selects a month and `--all` is explicit with no monthly
budget comparison. Test: `test_usage_default_month_and_all`.

### First-paying-customer workflow (implemented)

- New modes: `modes/first-customer/` (segment → qualification → conversations → pain validation →
  paid pilot → payment → measured value → convert/lost), `modes/product-discovery/` (validated
  problem → requirement → MVP → release → outcome), `modes/customer-success/` (value proof,
  renewal/expansion/churn learning).
- New `pilot` entity/template (`PL-NNNN`, `customers/pilots/`) with offer, CAD price, payment
  status/date, baseline, target, success metric, outcome and renewal decision.
- New `bin/funnel-report` / `just funnel` computes accounts, qualified opportunities, interviews,
  offered/paid/converted pilots and pilot value; `test_funnel_report`.
- New `skills/workforce-scheduling/SKILL.md` covers problem framing, buyer/user roles,
  qualification, competitor research categories, willingness-to-pay/pilot design, product signals
  and Canadian/legal boundaries without inventing market facts.
- `modes/weekly-review/` now includes funnel movement; `_templates/data-root/CONTEXT.md` maps
  `customers/pilots/`.

### First acceptance test (next founder action, not replaceable by code)

Have the agent ingest the 44-page business plan (not supplied to the repository) and execute
`modes/first-customer/`: choose the most credible initial segment, build qualified prospect records,
design a paid-pilot offer with target metric, and prepare the first Action Requests. The test of
success is a real customer agreeing to pay, not a report. The repository now provides the records,
workflow, funnel and safety gates for that test.

## 3. Remaining gaps and next milestones

1. **Model-judged evaluation suite** — realistic cases and rubrics for research, prospect
   qualification, interview synthesis, pricing, outreach, finance; independent reviewer baseline
   scores. Deterministic tests (26 methods) cover mechanics and security only.
2. **Real external adapters** — email/calendar/CRM implementations with OAuth, provider idempotency
   and real verification endpoints; no external integration is shipped (past tests use fixture
   adapters).
3. **Multi-founder hub deployment** — dedicated host, OS users/group, WireGuard/SSH, permissions,
   concurrent-write test, offsite encrypted backup and passphrase custody; procedure documented but
   not automated.
4. **Scheduled background runs** — systemd timers that only create internal reports/pending actions.
5. **Local model tier and runtime compatibility validation** — configure a loopback local runtime
   behind `bin/model-gateway`; validate alternate runtime (OpenCode/Claude Code/Codex) with same
   golden cases.
6. **Canadian knowledge library deepening** — jurisdiction checklists and grant/program verification
   routines beyond source entry points.

## 4. Verification commands

```bash
unset BIZ_DATA_DIR BIZ_ACTOR
just test                         # 26 deterministic tests
just check                        # repo + data validation
just doctor-sandbox               # should fail outside sandbox (expected)
just lint-md archive/seed/2026-12-28-master-mission.prompt.md
python3 bin/model-gateway --check restricted
just funnel
```
