# Approval policy

The founders retain ultimate authority. The agent may perform authorized internal work, research
and document preparation. Consequential external actions need an approved Action Request.

## Always requires approval

- Sending external business communications or contacting prospects.
- Publishing content.
- Spending money, purchasing services, entering agreements, financial commitments.
- Filing legal or governmental documents.
- Hiring or terminating employees.
- Sharing confidential company or customer information.
- Deploying changes to production.

## Action Request lifecycle

1. **Prepare** — `bin/propose-action` writes `actions/pending/AR-NNNN.json` with exact content and
   a SHA-256 digest binding kind, summary, target, content, amount, data classes and the bound
   adapter hash. It requires a complete adapter (`command` and `verify_command`) already configured
   in `config/adapters.json` and snapshots that adapter into the action. For `send_email`, the
   contact must have an email and `consent_basis`, must not be `do_not_contact`, and the target must
   match the contact email.
2. **Approve** — an authorized founder runs `bin/approve-action AR-NNNN` on their own interactive
   terminal **outside the agent sandbox**. Identity is the real effective UID resolved through the
   OS account database (`geteuid` + passwd), never `USER`/`LOGNAME`/`BIZ_ACTOR`. Policy `approvers`
   holds numeric UIDs (preferred) or passwd-resolved OS usernames. The founder reviews the full
   escaped preview and types `yes`. Approval rechecks the contact guard and that the current
   adapter configuration still matches the action's bound hash; edits or adapter changes invalidate
   approval. Approvals record `approver` and `approver_uid`. Any amount above
   `two_person_above_cad` needs two distinct approver UIDs.
3. **Execute** — an authorized founder runs `bin/execute-action AR-NNNN` outside the sandbox.
   Execution rechecks approvals, contact consent/do-not-contact/target match, digest, adapter
   snapshot and current adapter hash. It passes `BIZ_IDEMPOTENCY_KEY=<action id>` and requires the
   adapter to return JSON `{"verified": true, "external_id": "..."}`; a separate `verify_command`
   must confirm the same external ID. Timeouts, failures after starting, malformed output or failed
   verification mark the action `execution_state: uncertain` and block retry until external state is
   reconciled. A missing/changed adapter or missing verification command fails closed.
4. **Reconcile** — if the outcome is uncertain, re-check external state before retrying. Never retry
   blindly. Create a new action only after confirming the previous external action did or did not
   happen; record the reconciliation.

The agent never edits approval scripts, policy thresholds, adapters, receipts or audit logs. Any such
change is a founder-approved system change recorded in the system repository.

## Enforcement boundary

- The runtime runs under a dedicated OS user (e.g., `bizagent`) that is **not** an approver and
  cannot write `config/`, `actions/approved/`, `actions/executed/`, `actions/rejected/` or the
  approval/execution scripts.
- Run the agent through `bin/sandbox-run` (bubblewrap) so the repo and protected data paths are
  read-only inside the sandbox and `BIZ_SANDBOXED=1` is set. Approval, execution and capability
  promotion refuse to run when `BIZ_SANDBOXED=1`.
- Same-user development setups protect against ordinary mistakes and automation, not a determined
  operator with the founder's OS session. Do not treat local development checks as production
  isolation.

## Internal writes

Non-destructive internal records may be written directly by modes. Destructive internal changes
(delete, archive, overwrite, bulk status rewrite) need a before/after preview and explicit yes.
Corrections create new records or append to `log/corrections.jsonl`; never silently overwrite.

## Verification

Never claim an external action succeeded until the adapter and verification command confirm the
same external outcome and the receipt is recorded. The four states are distinct: recommendation,
prepared, approved, executed. Uncertain attempts are not executed evidence.
