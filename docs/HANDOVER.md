# Founder handover and operating runbook

## 1. First-time setup

```bash
cd /path/to/business-agent
export BIZ_DATA_DIR="$HOME/data/business-agent"   # private, backed up, outside git
export BIZ_ACTOR="your-founder-handle"
just init-data
```

Edit the private files:

- `$BIZ_DATA_DIR/profile/company.md` — identity, jurisdiction, stage, priorities, constraints.
- `$BIZ_DATA_DIR/profile/policies.md` — founder roles, approval limits, data handling, professional
  review items.
- `$BIZ_DATA_DIR/config/policy.json` — approver **OS usernames**, `two_person_above_cad`,
  data-class routes. The template ships `approvers: []`; set real OS usernames here.
- `$BIZ_DATA_DIR/config/models.json` — task routing tiers and `monthly_budget_cad`.

Then verify:

```bash
just doctor
just check
just test
```

Configure the runtime to load `skills/` and start it in the repository directory so it reads
`AGENTS.md`; see `adapters/README.md`.

## 2. Daily interaction

- Ask in business terms: "research whether Ontario restaurants need a specific licence before we
  sell scheduling software", "run the weekly review", "review the pipeline", "draft outreach to the
  owner of Acme Diner".
- The agent routes through `modes/<name>/CONTEXT.md`, reads exact inputs, writes outputs under
  `$BIZ_DATA_DIR/outputs/` and records under the data root, and ends with `just check`.
- Start a session cold: the agent reads `AGENTS.md` and `$BIZ_DATA_DIR`; for recovery ask for
  `modes/recover/` or run `just status`.

## 3. Approvals for external actions

1. Agent prepares a draft and an Action Request:
   `actions/pending/AR-NNNN.json` with exact content and a digest.
2. Founder reviews on their own interactive terminal (piped input is refused; approval identity is
   the OS username, not `BIZ_ACTOR`):
   ```bash
   just status
   just approve AR-NNNN     # shows the full preview; type yes to approve
   ```
3. If the amount is above `two_person_above_cad`, a second distinct approver OS user must approve
   the same digest before it moves to `actions/approved/`.
4. Execute only through the configured adapter:
   ```bash
   just execute AR-NNNN
   ```
   With no adapter configured the action stays approved and is not sent. A failed, timed-out or
   unverified adapter result keeps it approved and logs an audit failure; reconcile external state
   before retrying.
5. Inspect executed receipts in `actions/executed/AR-NNNN.json` and `log/audit.jsonl`.

Approve only after reading the preview. Editing the action content invalidates the digest and is
refused.

## 4. Knowledge, corrections and inspection

- All company knowledge is plain files in `$BIZ_DATA_DIR`; open them in any editor. `just search
  "<query>"` uses the derived SQLite index; `just index` rebuilds it.
- Research sources: `knowledge/sources/S-xxxxxxxx.json` metadata + `.body.txt` immutable snapshot;
  notes live in `knowledge/notes/` and cite `[S-xxxxxxxx]`; verify with `just check`.
- Corrections: ask the agent to record a correction/preference, or run
  `python3 bin/append-ledger corrections --json '{"record":"H-0001","note":"..."}'`. Corrections are
  attributed and dated.
- Destructive internal changes need a preview and explicit yes. Archive instead of delete where
  possible; financial records should be kept at least six years (confirm with your accountant).

## 5. New capabilities

Ask for a capability; the agent follows `modes/build-capability/CONTEXT.md`:

1. Proposal record in `$BIZ_DATA_DIR/proposals/`.
2. Staged skill in `skills/_staging/<name>/` or a tested script change.
3. `just test` and `just check` results recorded; the staged skill SHA-256 is written into the
   proposal as `skill_sha256: <hash>`.
4. Founder reviews the staged change, sets the proposal status to `approved`, and on their own
   terminal runs
   `python3 bin/promote-capability <name> --proposal P-NNNN` (add `--replace` to archive an existing
   version under `skills/_archive/`). Promotion requires an approved proposal containing the exact
   hash and interactive confirmation.
5. Rollback: restore the archived skill or revert the repository commit; data is untouched.

## 6. Backup, recovery and audit

- Snapshot: `just snapshot` commits the data root locally (`.cache/`, `.locks/`, `local/`,
  `secrets/` excluded).
- Verify restore: `just restore-check` exports the latest snapshot to a clean temp directory and
  validates it. Run this after setup and quarterly.
- Offsite: use an encrypted backup tool (restic/borg) on `$BIZ_DATA_DIR`; keep the passphrase
  separately; periodically restore to a clean directory and run
  `python3 bin/restore-check --dir <copy>`.
- Audit: `log/audit.jsonl`, `log/corrections.jsonl`, `log/egress.jsonl`, `log/usage.jsonl`,
  `actions/*/`, and `git log` in the data root. Ledgers are append-only and hash-chained (`just
  check` verifies).
- After interruption: `just doctor`; `just status`; `just check`; inspect `actions/`; rebuild index
  with `just index`; never blind-retry an uncertain external action.

## 7. Replacing the model or runtime

- Model/provider: update runtime credentials and `$BIZ_DATA_DIR/config/models.json`. No company
  data moves. Run `just test`, `just check`, and a representative research task; compare output.
- Runtime: open the same repository and `$BIZ_DATA_DIR` in another runtime (OpenCode, Claude Code,
  Codex, etc.), configure it to read `AGENTS.md` and `skills/`. Session history is not required;
  canonical state is on disk.
- Retire the old runtime's session logs independently; they were never the system of record.

## 8. Multi-founder setup (not yet automated)

Use one always-on self-hosted Linux host as the data-root hub:

1. Create a Unix group (e.g., `company`) and add founder accounts plus a dedicated runtime account
   (e.g., `bizagent`). Set `$BIZ_DATA_DIR` group ownership with `chmod 750` on directories and `640`
   on files (`setgid` on directories).
2. Founders reach the host over SSH/WireGuard/Tailscale; avoid simultaneous offline writes.
3. Policy `approvers` must list founder **OS usernames**, not friendly handles. `BIZ_ACTOR` is only a
   display/audit alias for records. For real approval separation, the runtime runs as `bizagent`,
   which is not an approver and cannot write `config/`, `actions/approved/`, `actions/executed/` or
   approval/audit scripts; founders approve and execute from their own OS accounts.
4. Store credentials in environment files readable only by the relevant user (`600`), never in the
   data root or repository.
5. Test concurrent writes, approval attribution and restore before real customer data is added.
