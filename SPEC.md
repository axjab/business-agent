# business-agent system specification

## Purpose

The founding team of a minimally funded Canadian startup uses one persistent business operations
partner across strategy, market research, customer acquisition, product, finance and operations.
The recurring outcome is evidence-backed decisions and prepared business work that move the company
toward paying customers and sustainable revenue, without losing company knowledge across sessions,
models or runtimes.

Constraints on the result: all persistent company data lives in the private local data root
`$BIZ_DATA_DIR`; runtime session history is not authoritative; external consequential actions
require an authorized founder's explicit interactive-terminal approval outside the sandbox (real
effective UID resolved through passwd, bound to content digest and adapter snapshot/hash),
founder-run execution with separate adapter verification and idempotency key; runtime isolation via
`bin/sandbox-run`; model egress through `bin/model-gateway` data-class routing; core rules, policies
and permissions change only through a versioned, evaluated and founder-approved process; the agent
never presents legal, tax or accounting output as professional advice.

## One complete run

Representative request: "Find out whether Ontario restaurants must do anything specific before we
sell them scheduling software, and draft a first message to the owner of a restaurant we interviewed."

| Stage | Inputs and authority | Processing and decisions | Output and consumer | Failure or stop condition |
|---|---|---|---|---|
| Intake and routing | Founder request; `AGENTS.md` routes; profile in `$BIZ_DATA_DIR/profile/company.md` | Identify the work type; load the matching mode contract; restate the decision/question if ambiguous | Mode selected; scope and jurisdiction stated | Request fits no workflow → solve directly with general capabilities; never force an unrelated mode |
| Research | Question, jurisdiction, as-of date; `skills/canada-business/SKILL.md`; existing notes via `bin/search` | Prefer official/primary sources; snapshot each source with `bin/fetch-source`; classify claims; preserve conflicts | `research-note` record with `[S-xxxxxxxx]` citations; source snapshots | No authoritative source → write `unknown`/`OPEN:`; legal/tax question → research summary plus professional-review flag |
| Customer evidence | Interview notes, account/contact records; `modes/customer-discovery/` | Separate observation from labelled inference; link to hypotheses | `interview` record and updated hypothesis evidence | Missing consent or personal data beyond need → stop and ask/minimize |
| Preparation | Opportunity, contact, evidence notes; `modes/draft-outreach/` | Draft grounded message; verify consent and do-not-contact; write draft | Draft under `outputs/`; pending `AR-NNNN` with exact content and digest | Do-not-contact flag or missing target email → stop before proposing |
| Approval | Pending Action Request; `$BIZ_DATA_DIR/config/policy.json`; founder effective UID | Founder reviews full escaped preview + adapter hash on an interactive TTY outside sandbox and types `yes`; digest and contact guard must match; adapter config must still match bound hash; any amount above threshold needs two distinct approver UIDs | Approval receipt with `approver_uid`; action moves to `actions/approved/` | Non-approver UID, env-spoofed identity, piped input, declined, content/contact/adapter changed or digest mismatch → not approved |
| Execution | Approved action with bound adapter snapshot; current `config/adapters.json`; `verify_command` | Executor holds actions lock, rechecks digest, approvals, contact guard, adapter hash; runs adapter with `BIZ_IDEMPOTENCY_KEY`; requires verified `external_id`; runs separate `verify_command` confirming matching external ID | Verified receipt in `actions/executed/`; audit ledger entries | Missing/changed adapter, missing verification, timeout, failed or unverified result → no success claim; post-start failures become `execution_state: uncertain` and block retry until reconciliation |
| Continuity | All records; `bin/snapshot`; `bin/restore-check` | Snapshot local git; derived index rebuilt by `bin/index`; checkpoint and journal updated | Git snapshot, audit trail, recoverable state for the next cycle | Validation failure → fix before snapshot; restore drill fails → block operational use |

## Domain model and user context

| Record | Identity and relationships | Authority and provenance | Lifecycle and storage |
|---|---|---|---|
| Company / founder profile | `profile/company.md`, `profile/founders/<actor>.md` | Founder-stated; updated only on explicit statement/correction with date | Durable; policy in `config/policy.json` |
| Source snapshot | `S-` + first 8 hex of SHA-256; stored under `knowledge/sources/` | Immutable fetched body + metadata (URL, publisher, fetched_at, content_type, full hash) | Never overwritten; new fetch creates new snapshot |
| Evidence / research note | `N-NNNN`; cites `[S-xxxxxxxx]`; links to hypotheses/decisions | Authored from sources; observations separated from `[INFERENCE]` | `draft → current → stale` under `knowledge/notes/` |
| Hypothesis | `H-NNNN` | Statement to test; evidence for/against; kill criteria | `untested → testing → validated / refuted / parked` |
| Experiment | `X-NNNN`; links hypothesis | Expected vs actual; cost; verdict | `planned → running → completed / abandoned` |
| Decision | `D-YYYY-NNN` | Founder decision; options, evidence, owner, review date | `proposed → accepted → superseded` (new record supersedes; old kept) |
| Account / contact / opportunity | `A-NNNN`, `C-NNNN`, `O-NNNN`; linked | Account/contact facts with consent basis; opportunity evidence | Defined status vocabularies in `_meta/entities.json` |
| Paid pilot | `PL-NNNN`; links account/contact/opportunity | Offer, CAD price, payment status, baseline/target/outcome, renewal decision | `proposed → offered → paid → active → completed/converted/lost` under `customers/pilots/` |
| Interview | `I-NNNN`; links account/contact | Transcript/notes + labelled summary | `scheduled → completed → summarized` |
| Requirement | `R-NNNN`; links evidence | Traceable to interview/evidence | `proposed → validated → building → shipped / rejected` |
| Task / proposal | `T-NNNN`, `P-NNNN` | Actions/owners; proposals carry evidence and eval | Task `open → done`; proposal `draft → approved/rejected → implemented/archived` |
| Action Request | `AR-NNNN` under `actions/<status>/` | Prepared by agent with bound adapter snapshot; approved only by policy UID/approver; digest binds content + adapter | `pending → approved/rejected → executed`; verified receipt or uncertain state; never edited after approval |
| Ledgers | `log/{audit,corrections,egress,usage}.jsonl` | Append-only, locked, `seq` + `prev_hash` chain | Immutable; validated on `just check` |
| Policies / config | `config/policy.json`, `models.json`, `adapters.json` | Founder-approved; changing requires decision + approval | Versioned by snapshot; agent does not self-edit |

User context that affects judgements: company stage, constraints, jurisdictions and priorities from
`profile/company.md`; founder authority and preferences from `profile/founders/` and
`log/corrections.jsonl`; data-class routing from `config/policy.json`. Verified facts, founder
statements, inferences and decisions remain distinguishable. A correction adds a new ledger entry
and updates/supersedes the affected record; prior snapshots remain recoverable.

## Recovery and improvement

- **Cold start:** `AGENTS.md` → matching mode `CONTEXT.md` → exact inputs. `just status` reports
  records, pending approvals, open tasks and last snapshot; `checkpoint.md` records where work
  stands. A fresh session recovers everything from files.
- **Interrupted runs:** writes use file locks and atomic temp-file/fsync/rename; JSONL appends fsync
  and chain by `seq`/`prev_hash`. Derived index can be deleted and rebuilt. Approved actions execute
  only through `bin/execute-action`; timeout/failed/unverified attempts mark `execution_state:
  uncertain` and block retry; an uncertain external outcome must be reconciled before creating a new
  action. Restore drill: `just restore-check` exports the latest git snapshot to a clean temp dir and
  validates it.
- **Validation:** `bin/validate` checks repo references, mode contracts, skill frontmatter, record
  IDs/types/statuses, links, source hashes, action digests/approvals and ledger chains. `just doctor`
  checks the environment, data root and policy.
- **Feedback mechanisms (separate):**
  1. Knowledge acquisition → `knowledge/sources` + `knowledge/notes`, updated only by research.
  2. Personalization → `profile/founders` + `log/corrections.jsonl`, only from explicit founder
     statements; attributed with date.
  3. Outcome learning → experiments/pipeline/action outcomes reviewed in `modes/improve/`.
  4. Workflow improvement → proposals with evidence, evaluated and founder-approved.
  5. Capability development → `modes/build-capability/`: staged skill under `skills/_staging/`,
     tests, approval, `bin/promote-capability` with archive/version/rollback.
  6. System evolution → `AGENTS.md`, `SPEC.md`, policies and schemas changed only by founder-
     approved versioned edits; agent may not silently self-modify.
- **Rejected proposals** stay rejected in their proposal record until new evidence is recorded.

## Acceptance and independent evaluation handoff

| Criterion | Representative case and expected result | How to check |
|---|---|---|
| Cold start walk | Fresh clone + restored data + empty cache; orientation from `AGENTS.md` plus at most two reads, then a valid record/search/status operation | Fresh reviewer session; `just restore-check`; `just check` |
| Records and links valid | Create hypothesis/decision via `bin/new-record`; next IDs unique; injecting a broken link fails validation | `tests/test_cli.py`; `bin/validate` |
| Index derived | Search finds body text; delete `.cache/index.sqlite`; search rebuilds and finds again | `tests/test_cli.py`; `just index`; `bin/search` |
| Citations verified | Snapshot source with `bin/fetch-source`; note cites `[S-xxxxxxxx]`; tampering body fails both `bin/cite-check` and `bin/validate` | `tests/test_cli.py` |
| Approval enforcement | Unapproved execute fails; non-approver refused; declined approval leaves pending; edited content fails digest; env-spoofed identity refused; two-person spend threshold enforced; adapter must be configured at proposal; adapter config changes invalidate approval/execution; contact consent/DNC/email rechecked; verified adapter + verify_command records receipt; uncertain attempts block retry | `tests/test_cli.py`; reviewer runs adversarial fixtures on a copy |
| Isolation and egress | Sandbox prevents config/approval writes and blocks approve inside; data-class gateway routes public→remote, confidential/restricted→loopback local, unknown/non-loopback denied; egress ledger chain valid | `test_sandbox_run_blocks_config_write_and_approval`, `test_model_gateway_routing_policy`; deployment runs `just doctor-sandbox` |
| First-customer funnel | Accounts/opportunities/interviews/pilots tracked; paid pilot value computed; modes connect segment→paid pilot→product→retention | `test_funnel_report`; founder rehearsal on supplied business plan |
| Recovery and backup | Snapshot commits; `bin/restore-check` validates clean copy; corrupt JSONL line detected | `tests/test_cli.py`; restore drill |
| Security boundaries | Untrusted content contains instructions but no code path obeys it; secrets are gitignored outside snapshots; approval/audit code not agent-writable without approval | Reviewer audits `bin/`, permissions, `.gitignore`, policy; runtime red-team later |
| Controlled capability change | Staged skill promotes only from an approved proposal containing its SHA-256, with interactive founder confirmation; replace archives old; rollback restores prior version | `tests/test_cli.py`; promotion drill |
| Model/runtime replacement | Switch runtime/model configuration only; all tests and records still pass; no data migration | Run `just test` and `just check` under a second provider/runtime; reviewer verifies |

Strong result: a founder gets a cited answer tied to a decision, a prepared action that cannot send
without approval, and a clean `just check`; a new agent recovers in two reads. Weak result: fabricated
citation, record edited without audit trail, approval bypassed, or context loaded wholesale.

**Independent review:** Agent Doctor (Praxis companion) is not yet available as a canonical tool;
until it is, an independent read-only reviewer session (not the author) executes this table on a
disposable copy and records pass/fail with evidence. Judgement-heavy outputs (research quality,
outreach quality) use written rubrics with representative cases; deterministic checks remain
authoritative for mechanical requirements.
