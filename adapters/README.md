# Runtime adapters

The system is runtime-agnostic: `AGENTS.md`, `modes/`, `skills/`, `bin/` and `$BIZ_DATA_DIR` carry
the behavior and state. Use any agent runtime that reads `AGENTS.md`, can run `bin/` commands, and
can load `skills/` (Agent Skills standard). Tested/primary: OMP. Alternates: OpenCode, Claude Code,
Codex.

## Setup (any runtime)

```bash
export BIZ_DATA_DIR="$HOME/data/business-agent"   # private, outside this repository
export BIZ_ACTOR="your-founder-handle"            # recorded in ledgers and approvals
just doctor
just init-data    # if the data root does not exist yet
just check
```

Start the runtime in this repository directory so it reads `AGENTS.md`.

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
