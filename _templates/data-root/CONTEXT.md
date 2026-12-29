# Company data root

Private, canonical company knowledge for business-agent. This directory is never committed to the
system repository. Files are authoritative; `.cache/` is derived and rebuildable.

## Map

| Path | Holds |
|---|---|
| `profile/` | Company facts, founder preferences, policies |
| `strategy/` | Business plan versions, hypotheses, experiments, decisions |
| `knowledge/` | Immutable source snapshots, evidence notes, domain notes |
| `customers/` | Accounts, contacts, pipeline opportunities, interviews, feedback, paid pilots (`pilots/`) |
| `product/` | Requirements, roadmap, releases, specs |
| `finance/` | Assumptions, actuals, budgets, funding candidates, models |
| `operations/` | Tasks, objectives, workflows, meetings, schedule registry |
| `outputs/` | Delivered reports and drafts, grouped by date |
| `actions/` | Action Requests: pending, approved, rejected, executed |
| `proposals/` | Capability and workflow improvement proposals |
| `inbox/` | Unprocessed founder documents |
| `log/` | Append-only audit, corrections, egress, usage logs, journal |
| `config/` | Machine-readable policy, model routes, adapters (no secrets) |
| `archive/` | Superseded records with pointers |

## Rules

- One home per fact; link instead of copying.
- Read only the inputs a mode names. Use `just search` or `bin/search` before loading files.
- Every write records the actor from `BIZ_ACTOR`.
- Never store secrets here; use environment variables or an OS keyring.
- Snapshot regularly with `just snapshot`; verify restores with `just restore-check`.
- Corrections append to `log/corrections.jsonl`; do not silently overwrite history.
- Destructive changes need a preview and explicit founder yes.

## Checks

Run `just check` (validation) and `just doctor` (environment). A fresh agent should orient from
`AGENTS.md` plus this file.
