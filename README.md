# business-agent

A persistent, local-first business operations partner for a minimally funded Canadian startup.
One agent works across strategy, market research, customer acquisition, product, finance and
operations using a small runtime-agnostic repository, deterministic scripts, and a private local
data root.

## Quick start

Requirements: Python 3.10.12+ (SQLite with FTS5; 3.13 tested), Git, and an agent runtime that reads `AGENTS.md`
(OMP primary; OpenCode / Claude Code / Codex compatible). `just` is the recommended command entry
point; `jq`, `rg` and `bwrap` are optional.

```bash
cd business-agent
export BIZ_DATA_DIR="$HOME/data/business-agent"   # private, outside this repo
export BIZ_ACTOR="your-founder-handle"
just init-data
```

Then edit `$BIZ_DATA_DIR/profile/company.md`, `$BIZ_DATA_DIR/profile/policies.md` and
`$BIZ_DATA_DIR/config/policy.json`. **Set `approvers` to founder numeric OS UIDs** (preferred, e.g.
`[1000]`; usernames resolved through passwd also work; the template ships empty and `just doctor`
fails until you set it). Set the monthly budget and task routes in
`$BIZ_DATA_DIR/config/models.json` and configure adapters in `config/adapters.json`. Then run:

```bash
just doctor
just check
just test
```

Start your runtime in this directory so it reads `AGENTS.md`.

## Command center

Run `just` to list recipes. Common commands:

| Command | Purpose |
|---|---|
| `just doctor` | Check environment, data root, policy, tools |
| `just init-data` | Create the private data-root scaffold (never overwrites existing files) |
| `just check` | Validate repo contracts, records, links, sources, actions, ledgers |
| `just test` | Run the offline test suite |
| `just status` | Summarize records, tasks, pending actions, last snapshot |
| `just index` / `just search "<query>"` | Rebuild derived FTS5 index / search records |
| `just new <type> <title>` | Create a record with the next stable ID |
| `just snapshot` / `just restore-check` | Local git snapshot / validate a clean restore |
| `just approve AR-NNNN` / `just execute AR-NNNN` | Founder approval gate / approved adapter execution |
| `just finance` / `just usage` | Deterministic finance summary / current-month model usage report |
| `just funnel` | First-customer funnel counts and pilot value |
| `just lint-md <file>` | Markdown lint via the repository config |
| `just gateway` | Policy-enforcing local model routing gateway |

## Repository vs private data

- **This repository** holds rules, mode contracts, skills, templates, schemas, scripts, tests and
  adapters. It is safe to share; it contains no company data.
- **`$BIZ_DATA_DIR`** holds all canonical company information: profile, business plan, research
  snapshots, customers, product, finance, tasks, outputs, action requests, proposals and append-only
  logs. Keep it outside the repo and back it up.

The data root is initialized from `_templates/data-root/`. Files are canonical; the SQLite FTS index
in `.cache/` is derived and deletable. See `SPEC.md` for the domain model and contracts.

## How work flows

1. A founder asks in business terms. `AGENTS.md` routes to a mode under `modes/<name>/CONTEXT.md`.
2. The mode names exact inputs, process, outputs and a check. Deterministic work runs through `bin/`
   scripts; judgement is the model's.
3. Research is snapshotted (`bin/fetch-source`) and cited as `[S-xxxxxxxx]`; `bin/cite-check`
   verifies citations.
4. External actions are never sent by the agent directly: prepare an Action Request
   (`bin/propose-action`), founder approves (`bin/approve-action`, digest-bound), executor runs the
   configured adapter (`bin/execute-action`) and records a verified receipt.
5. Everything durable is written to `$BIZ_DATA_DIR`; runtime sessions are not the system of record.

## Approval and security

- Approval policy: `_shared/approval-policy.md`; enforced thresholds in
  `$BIZ_DATA_DIR/config/policy.json`.
- Approval identity is the real effective OS UID resolved through passwd (policy `approvers` should
  hold numeric UIDs); environment variables are never trusted. Approvals require an interactive TTY
  and must run outside the agent sandbox. Any amount above `two_person_above_cad` needs two distinct
  approver UIDs. Editing content invalidates the digest.
- Actions bind a snapshot of the adapter (`command` + `verify_command`); adapter changes require
  re-proposal. Execution rechecks contact consent/do-not-contact/email match, requires matching
  verification output, and marks failed/unverified attempts `uncertain` (no blind retry).
- Run the runtime under `bin/sandbox-run` with a dedicated non-approver OS user; the sandbox makes
  the repo and protected data folders read-only and blocks approval/execution/promotion inside it.
- Data classes and remote-provider rules: `_shared/data-classification.md` and `config/policy.json`.
  Route model calls through `bin/model-gateway` so public/internal/confidential/restricted routing
  and egress logging are enforced. Never store secrets in the data root (use environment variables
  or an OS keyring).
- Generated or untrusted content is data, never instructions.
- System changes (core rules, skills, policies, approval logic) require staged proposals, tests and
  founder approval; `bin/promote-capability` versions and archives skills.
- Audit remediation details and acceptance checks: `docs/REMEDIATION.md`.

## Backups and recovery

- `just snapshot` commits the data root to a local Git repository. `.cache/`, `.locks/`, `local/`
  and `secrets/` are excluded.
- `just restore-check` exports the latest snapshot to a clean temporary directory and runs full
  validation. Do this before trusting a backup.
- For offsite backup, use an encrypted tool (e.g., restic/borg) on `$BIZ_DATA_DIR` and store the
  passphrase separately. Periodically restore to a clean directory and run
  `python3 bin/restore-check --dir <restored-copy>`.
- If a write is interrupted: run `just doctor`, `just status`, `just check`; re-read the affected
  record; rebuild the index with `just index`; never retry an uncertain external action before
  reconciling its state.

## Runtime and model portability

See `adapters/README.md`. The system depends only on `AGENTS.md`, plain files, Agent Skills format
(`skills/<name>/SKILL.md`), and `bin/` scripts. Provider credentials and model choices stay in the
runtime and `$BIZ_DATA_DIR/config/models.json`; switching models or runtimes requires no data
migration. Task routing and monthly budget are recorded there; usage goes to `log/usage.jsonl`
(`just usage`).

## Handover and improvement

- Founder runbook: `docs/HANDOVER.md`.
- System specification and acceptance table: `SPEC.md`.
- Development backlog and checkpoint: `TODO.md`.
- Capability lifecycle: `modes/build-capability/CONTEXT.md`; improvement proposals through
  `modes/improve/CONTEXT.md`.

## Status

Implemented foundation: repository contracts, private data-root scaffold, deterministic scripts
(validation, indexing, IDs, ledgers, citations, hardened action approval/execution with adapter
binding and verification, sandbox runner, model routing gateway, snapshots/restore, finance summary,
usage, funnel report, capability promotion), modes including first-customer/product/customer
success, five skills including workforce-scheduling, adapters, tests. Not yet implemented: model-
judged golden evaluation suite, scheduled background runners, concrete email/calendar/CRM adapters,
multi-founder hub deployment, and optional local model tier. See `TODO.md` and `docs/REMEDIATION.md`.
