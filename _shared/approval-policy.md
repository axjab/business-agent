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

1. **Prepare** — `bin/propose-action` writes `actions/pending/AR-NNNN.json` with the exact content and
   a SHA-256 digest binding kind, summary, target, content and amount.
2. **Approve** — an authorized founder (an OS username listed in `config/policy.json` `approvers`)
   runs `bin/approve-action AR-NNNN` on their own interactive terminal, reviews the full preview and
   types `yes`. Piped input is refused; approval binds to the digest shown. Editing content after
   approval invalidates the digest. Any action with an amount above `two_person_above_cad` needs two
   distinct approver OS users.
3. **Execute** — `bin/execute-action AR-NNNN` may call a configured adapter only for an approved,
   digest-intact action. Adapters live in `$BIZ_DATA_DIR/config/adapters.json`; no adapter means the
   action stays approved and is not sent. Execution records a verified receipt or an audit failure.
   Agents must never run approval, execution or capability promotion themselves.
4. **Reconcile** — if the outcome is unknown, re-check external state before retrying. Never retry
   blindly. Record the result.

The agent never edits approval scripts, policy thresholds or action receipts. Any such change is a
founder-approved system change recorded in the system repository.

## Enforcement boundary

The OS account is the approval identity, not `BIZ_ACTOR`. For real separation, run the agent under
a dedicated OS user (e.g., `bizagent`) while founders keep their own OS accounts listed in
`config/policy.json`. The runtime user must not own or write `config/`, `actions/approved/`,
`actions/executed/` or approval/audit scripts, and approval/execution run from a founder terminal.
Same-user setups protect against accidents and piped automation, not a determined operator with the
founder's OS session.

## Internal writes

Non-destructive internal records may be written directly by modes. Destructive internal changes
(delete, archive, overwrite, bulk status rewrite) need a before/after preview and explicit yes.
Corrections create new records or append to `log/corrections.jsonl`; never silently overwrite.

## Verification

Never claim an external action succeeded until the adapter confirms it and the receipt is recorded.
The four states are distinct: recommendation, prepared, approved, executed.
