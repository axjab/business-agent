# ADR-001: Runtime-agnostic role agent with local files and deterministic scripts

## Status

Accepted for implementation (M0/M1 foundation).

## Context

The founders need one persistent business operations partner for a Canadian startup, with minimal
capital, strict local data ownership, multi-founder collaboration, auditable external-action
approvals, and the ability to add capabilities over years without platform lock-in.

## Decision

1. **Approach B:** keep a runtime-agnostic role-agent repository (`AGENTS.md`, `modes/`, `skills/`,
   `bin/`, templates, schemas) executed on an existing coding-agent runtime (OMP primary; OpenCode /
   Claude Code / Codex compatible).
2. **Separate private data root:** `$BIZ_DATA_DIR` holds canonical company data; the repository
   holds only reusable system code and public-safe rules.
3. **Files canonical, SQLite derived:** Markdown records with YAML frontmatter, JSON configs,
   append-only JSONL ledgers; SQLite FTS5 only as a rebuildable search index.
4. **Deterministic gates around model judgement:** scripts perform validation, IDs, locks, ledger
   writes, source snapshots, citation checks, action digests/approvals/execution, snapshots and
   restore checks. Prompt instructions are not treated as security boundaries.
5. **Approval by digest:** external actions go pending → approved → executed with a content digest
   and configured adapter; no adapter means fail closed.
6. **Capability lifecycle:** skills staged under `skills/_staging/`, tested, founder-approved and
   promoted with versioning/archiving; core rules/policies require explicit founder-approved change.

## Consequences

- Positive: low build cost; standard formats; no database server or SPA; easy model/runtime swap;
  deterministic tests; approvals enforceable outside the model.
- Trade-offs: no browser UI yet; multi-founder hub deployment and external adapters are manual/next
  milestones; model-judged evaluation still depends on the chosen runtime; local models limited on
  the current host (7.8 GiB RAM, no Ollama/GPU).
- Rejected: Paperclip/Hermes as core (platform-bound stores/scope), custom agent kernel (time and
  maintenance), career-ops/Vibe-Trading wholesale (domain mismatch, size), vector database now
  (unmeasured need).

## References

- `SPEC.md` — contracts, domain model, acceptance.
- `_shared/approval-policy.md`, `_shared/evidence-policy.md`, `_shared/data-classification.md`.
- `docs/HANDOVER.md` — operating runbook.
