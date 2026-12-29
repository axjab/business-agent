# Change: update, correct or archive an existing record safely

One job: apply an internal change to existing records with a preview for destructive changes and a
correction trail for factual changes.

## Inputs
- Working (this run): the founder's request.
- Working (this run): the current state of each affected record, re-read immediately before writing.
- Reference (every run): `$BIZ_DATA_DIR/config/policy.json`, `_shared/approval-policy.md`.

Do NOT load: unrelated records or historical archives unless needed to resolve a correction.

## Process
1. Identify the exact record IDs and paths; if zero or several match, show candidates and ask.
2. Classify the change:
   - **Destructive**: delete, archive, overwrite history, bulk status rewrite, removing links/notes,
     or anything reaching outside the data root. Show a before/after preview listing each record and
     wait for an explicit yes to that preview.
   - **Non-destructive**: field edit, appending a note, status progression, adding a link.
3. For factual corrections, append an entry to `$BIZ_DATA_DIR/log/corrections.jsonl` with
   `bin/append-ledger corrections --json '{"record":"H-0001","field":"...","old":"...","new":"...","source":"founder"}'`
   and update the record. Never silently rewrite history; preserve superseded decisions.
4. Re-read the record right before writing. Write atomically; if a write outcome is uncertain,
   re-read before retrying. Never retry blindly.
5. Record the change with `bin/append-ledger audit --json '{"event":"record_changed","id":"...","path":"..."}'`.
6. Never edit approval scripts, policy thresholds, receipts or audit logs by hand. Policy changes go
   through founder approval and a new policy file version.

## Outputs
- Updated record(s) and correction/audit ledger entries.

## Check
Run `just check`. No destructive write happened without an explicit yes to the preview; correction
is traceable; every result is confirmed from the written file.
