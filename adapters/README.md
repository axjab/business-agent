# Runtime adapters

The system is runtime-agnostic: `AGENTS.md`, `modes/`, `skills/`, `bin/` and `$BIZ_DATA_DIR` carry
the behavior and state. Use any agent runtime that reads `AGENTS.md`, can run `bin/` commands, and
can load `skills/` (Agent Skills standard). Tested/primary: OMP. Alternates: OpenCode, Claude Code,
Codex.

## Setup (any runtime)

Production/deployment rule: the agent runtime must run under a dedicated OS user (not a founder
approver) inside `bin/sandbox-run`. Approval and execution run outside the sandbox from a founder's
own OS account.

```bash
export BIZ_DATA_DIR="$HOME/data/business-agent"   # private, outside this repository
export BIZ_ACTOR="your-founder-handle"            # recorded in ledgers and approvals
just doctor
just init-data    # if the data root does not exist yet
just check
```

Start the runtime in this repository directory so it reads `AGENTS.md`.

## Sandboxed runtime

`bin/sandbox-run` wraps a command in bubblewrap (`bwrap`) with:

- host system directories read-only; `/tmp` and `/dev` isolated;
- the repository read-only by default (`--repo-rw` only for explicit capability development);
- `$BIZ_DATA_DIR` read-write, with `config/`, `actions/approved/`, `actions/executed/` and
  `actions/rejected/` remounted read-only inside the sandbox;
- a writable runtime home at `$BIZ_DATA_DIR/local/runtime-home` (override with `--runtime-dir`);
- `BIZ_SANDBOXED=1` exported, which makes approval/execution/promotion scripts refuse to run.

Example (add `--allow-network` only when the runtime needs approved network calls):

```bash
bin/sandbox-run -- /path/to/agent-runtime
```

Network isolation is default-off. `just doctor-sandbox` (or `bin/doctor --require-sandbox`) fails
outside the sandbox.

## Model egress gateway

Route model calls through `bin/model-gateway` so data-class policy is enforced and logged. Start it
on loopback:

```bash
BIZ_GATEWAY_REMOTE_URL="https://approved-provider.example" \
BIZ_GATEWAY_LOCAL_URL="http://127.0.0.1:11434" \
BIZ_GATEWAY_REMOTE_API_KEY="$PROVIDER_KEY" \
python3 bin/model-gateway
```

Configure the runtime provider base URL to `http://127.0.0.1:8787/<data_class>/v1` (for example
`/public/v1` or `/confidential/v1`) and never point the runtime directly at a remote provider in
production. See `_shared/data-classification.md` for routing rules and denial behavior. Check a
class with `python3 bin/model-gateway --check <data_class>`.

## Skills discovery

The skills live in `skills/<name>/SKILL.md` (open Agent Skills format). Point the runtime's skills
configuration at this repository's `skills/` directory, or install/copy the skill directory into the
runtime's user skills location. Keep one copy: do not fork skills into two places.

- **OMP:** add the repository's `skills/` directory to `skills.customDirectories` in OMP settings
  (`adapters/omp-settings.example.json` shows the shape; confirm the key names against the OMP
  version you run). OMP reads `AGENTS.md` from the repository root.
- **OpenCode:** add the absolute path to `skills/` under `"skills"` in project/user configuration,
  or symlink `skills/` into `.opencode/skills/` after ensuring the runtime follows symlinks.
- **Claude Code:** `AGENTS.md` is read from the project; skills are loaded from `.claude/skills/`.
  Copy or link each active skill folder there, or invoke the skill file paths explicitly.
- **Codex:** reads `AGENTS.md`; point its skill discovery at `skills/` or copy active skills to its
  skills directory.

## Session start hook (optional)

`adapters/session-start-hook.sh` runs `bin/init-check --hook` on `SessionStart`. It reports data-root
or policy failures to both the user and the agent. Wire it into the runtime's hook configuration if
supported (for example a Praxis `.agents/hook.d/SessionStart/` drop-in). Without hooks, run
`just doctor` at the start of a session.

## Model and provider configuration

Runtime settings hold provider credentials (environment variables/keyring, never in this repo).
Task-class routing and budget live in `$BIZ_DATA_DIR/config/models.json`; data-class egress rules
live in `$BIZ_DATA_DIR/config/policy.json`. Changing providers must not require changing any file in
this repository or the data root layout.
