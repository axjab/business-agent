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

## Technical enforcement

`bin/model-gateway` is a local OpenAI-compatible routing proxy. Configure the runtime's provider
base URL per data class:

- `http://127.0.0.1:8787/public/v1` and `/internal/v1` → `BIZ_GATEWAY_REMOTE_URL` when policy allows
  remote processing.
- `http://127.0.0.1:8787/confidential/v1` and `/restricted/v1` → a loopback local model at
  `BIZ_GATEWAY_LOCAL_URL` (e.g. `http://127.0.0.1:11434`). Restricted data never routes remotely,
  even if a remote URL is configured.
- Requests without a data-class prefix, unknown classes, or non-loopback local URLs for
  confidential/restricted data are denied (HTTP 403) and logged.
- Every intent and response (data class, route, upstream host, model, bytes, status; never content)
  is appended to `log/egress.jsonl` before forwarding. Logging failure refuses the request.

Run it with `just gateway` (or `python3 bin/model-gateway`). Verify a class decision with
`python3 bin/model-gateway --check restricted`. The gateway only enforces policy when the runtime is
actually configured to call it; direct provider configuration bypasses it and must be prohibited in
deployment.

## Model routes (starting defaults)

| Task | Suggested tier |
|---|---|
| Classification, extraction, summarization of confidential data | Local model or cheapest approved |
| Research synthesis and drafting | Mid-tier approved model |
| High-stakes strategy, finance and legal-research review | Frontier model, sparingly |

Configuration lives in `$BIZ_DATA_DIR/config/models.json`.
