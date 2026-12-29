# Draft outreach: prepare a message and an Action Request; never send

One job: draft a personalized external message grounded in records and stage it for founder approval.

## Inputs
- Working (this run): the founder's request, target account/contact/opportunity IDs.
- Working (this run): the exact account, contact and opportunity records; relevant evidence notes.
- Reference (every run): `$BIZ_DATA_DIR/profile/company.md`, `_shared/evidence-policy.md`,
  `_shared/data-classification.md`, `_shared/approval-policy.md`,
  `skills/evidence-and-citations/SKILL.md`, `_templates/outputs/outreach.md`.

Do NOT load: unrelated customer records, full source archive, or finance records.

## Process
1. Read the target contact and account fresh. Check `do_not_contact` and `consent_basis`. If the
   contact is marked do-not-contact, or the target is missing, stop and say why.
2. Ground every claim in the company profile or evidence records. Do not invent customer names,
   metrics, commitments or case studies. Keep the message short and tied to the prospect's problem.
3. Write the draft to `$BIZ_DATA_DIR/outputs/YYYY/MM-DD-outreach-<slug>.md` following
   `_templates/outputs/outreach.md`; write the exact message text (subject + body only) to
   `$BIZ_DATA_DIR/local/outbound-<slug>.txt`.
4. Create an Action Request with the exact message content:
   `bin/propose-action --kind send_email --summary "<purpose>" --target "<email>" --contact <C-NNNN> --content-file "$BIZ_DATA_DIR/local/outbound-<slug>.txt" --data-class confidential`.
   The content file must contain only the outbound message, never the whole report. The script
   refuses contacts marked do-not-contact. If an email is missing, stop before proposing.
5. Append one activity line with `bin/journal "outreach draft <AR-id> <account>"`.
6. Reply with the draft path, Action Request ID, and what the founder must review. Never approve or
   execute the action; founders run those commands themselves.

## Outputs
- `$BIZ_DATA_DIR/outputs/YYYY/MM-DD-outreach-<slug>.md`.
- `$BIZ_DATA_DIR/actions/pending/AR-NNNN.json`.

## Check
Run `just check` and `bin/cite-check <draft>` if the draft cites sources. The action is pending, its
digest matches its exact content, the contact is not do-not-contact, and no message was sent.
