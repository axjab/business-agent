# Customer discovery: design interviews and synthesize what was said

One job: produce a discovery guide or turn an interview into evidence about problems and willingness
to pay.

## Inputs
- Working (this run): interview guide request, or the transcript/notes file and its account/contact.
- Reference (every run): `_shared/evidence-policy.md`, `_shared/operating-principles.md`,
  `skills/customer-interviews/SKILL.md`.
- Existing records: search accounts, contacts, interviews and hypotheses with `just search`.

Do NOT load: unrelated interviews, full transcripts of other customers, or financial records.

## Process
1. If asked for a guide: write a problem-focused guide to
   `$BIZ_DATA_DIR/outputs/YYYY/MM-DD-interview-guide-<slug>.md` using past behaviour, current
   workaround, frequency, cost, decision process and willingness-to-pay questions. Do not pitch.
2. If given interview notes: create an interview record with
   `bin/new-record interview --title "<account/contact interview>" --field account="A-..." --field contact="C-..." --status completed`.
   Keep verbatim observations separate from labelled `[INFERENCE]` findings.
3. Link the interview to hypotheses and note whether each is supported, contradicted or still
   untested. Update hypothesis status only when the evidence is explicit; append corrections rather
   than overwriting history.
4. Capture follow-ups as task records with `bin/new-record task` when the founder agrees.
5. Append one activity line with `bin/journal "customer discovery <id>"`.
6. Reply with the record path, strongest findings (with quotes or pointer), contradictions, and the
   next test. Minimize personal information; do not record sensitive identifiers.

## Outputs
- `$BIZ_DATA_DIR/customers/interviews/I-NNNN-<slug>.md` or a guide under
  `$BIZ_DATA_DIR/outputs/YYYY/`.
- Optional `task` records.

## Check
Run `just check`. Observations and inferences are separated; personal data is minimized; hunts for
evidence of willingness to pay are not replaced by positive feedback; no unsupported claims.
