# Build capability: propose, stage, evaluate and promote a new skill or workflow

One job: turn a repeated gap into a controlled, approved, reversible capability. One-off tasks use
general capabilities and stop there.

## Inputs
- Working (this run): the founder's request and evidence of recurrence (corrections, failures,
  repeated tasks, search hits in `$BIZ_DATA_DIR/log/`).
- Reference (every run): `_shared/approval-policy.md`, `_meta/entities.json`, `SPEC.md`.
- Existing capabilities: `skills/*/SKILL.md`, `modes/*/CONTEXT.md`, `bin/`.

Do NOT load: unrelated customer/financial records or the whole source archive.

## Process
1. Check the threshold: roughly 3+ occurrences, or high value/risk, or a required control. If not
   met, solve the task directly and say why no capability was created.
2. Create a proposal with `bin/new-record proposal --title "<capability>" --field kind="capability" --field problem="..." --body "..."`.
   State trigger evidence, inputs, outputs, deterministic vs judgement steps, data classes touched,
   permissions, risks, test cases and rollback.
3. For a knowledge/procedure skill, write `skills/_staging/<kebab-name>/SKILL.md` with frontmatter
   `name` equal to the folder name and a clear `description` (when to use it). Add references or
   scripts beside it only when needed.
4. For a deterministic operation, add a small stdlib script under `bin/` and a test under `tests/`;
   run `just test`. For changes to an existing mode or script, keep the diff minimal and preserve
   contracts.
5. Run `just test` and `just check`. Compute the staged skill hash with
   `sha256sum skills/_staging/<name>/SKILL.md` and record it in the proposal body as
   `skill_sha256: <hash>`. Ask the founder to review the exact change, set the proposal status to
   `approved`, and run the promotion on their own terminal; never self-approve.
6. Founder promotion command:
   `bin/promote-capability <name> --proposal P-NNNN` (add `--replace` to archive an existing skill).
   The script requires an approved proposal containing the exact staged hash and interactive
   founder confirmation. For a new mode, the founder approves the diff, then add
   `modes/<name>/CONTEXT.md`, a route in `AGENTS.md`, and `just check`.
7. Append one activity line with `bin/journal "capability <name> proposal P-NNNN"`.
8. Reply with the proposal, evaluation result, what changed, and how to roll back (`git revert` or
   restore the archived skill).

## Outputs
- Proposal under `$BIZ_DATA_DIR/proposals/`.
- Staged or active capability, tests, and eval receipt.

## Check
Run `just test` and `just check`. No core policy, approval logic or permissions changed without
founder approval; rejected proposals stay rejected; rollback path is stated.
