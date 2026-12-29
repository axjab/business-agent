# Data classification and egress

Local storage does not mean local processing. This policy decides what may leave the host.

| Class | Examples | Default processing |
|---|---|---|
| **public** | Published website copy, public filings, press releases | Any approved provider |
| **internal** | Strategy drafts, product plans, non-sensitive business notes | Approved remote providers unless policy says otherwise; local preferred for bulk |
| **confidential** | Customer records, prospect contact data, contracts, pricing, financial records, interview transcripts | Local model by default; remote only under an explicit founder-approved policy and provider terms |
| **restricted** | Secrets, credentials, government IDs, payroll/sin/tax identifiers, health information | Never sent to remote services or written into prompts, logs or memory |

Machine-readable defaults live in `$BIZ_DATA_DIR/config/policy.json` under `data_classes`.
Founders may tighten them; loosening requires an explicit policy change recorded as a decision.

## Rules

- Before using a remote model or external API, determine the highest data class in the request.
- If the class is confidential or restricted and no approved route exists, use a local model or
  redact/aggregate first; if neither is possible, ask the founder.
- Log every external fetch and remote model use to `log/egress.jsonl` with data class, purpose,
  provider/model and timestamp (never the content or secrets).
- Never store secrets in the data root's versioned files. Keep credentials in environment variables
  or an OS keyring; exclude `secrets/` from snapshots.
- Review provider data-retention and training terms before authorizing a provider for a data class.
- Self-hosting the agent does not by itself make a remote model private.

## Model routes (starting defaults)

| Task | Suggested tier |
|---|---|
| Classification, extraction, summarization of confidential data | Local model or cheapest approved |
| Research synthesis and drafting | Mid-tier approved model |
| High-stakes strategy, finance and legal-research review | Frontier model, sparingly |

Configuration lives in `$BIZ_DATA_DIR/config/models.json`.
