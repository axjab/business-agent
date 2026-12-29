---
name: customer-interviews
description: Use when designing customer discovery interviews or synthesizing interview notes. Focuses on past behavior, current workarounds, cost, decision process and willingness to pay while separating observation from inference.
---

# Customer discovery interviews

## Designing a guide

Ask for past behaviour, not hypothetical enthusiasm. Keep the guide under 30 minutes and avoid
pitching the product until the end, if at all.

Sequence:

1. Context: role, business, how scheduling/shift work is done today.
2. Current process and workaround: walk me through the last time this happened.
3. Frequency and impact: how often, what does it cost in time/money/errors?
4. Tools and budget: what do they already pay for, who approves purchases, what triggers a switch?
5. Evidence of willingness to pay: "Have you paid or tried to pay to solve this? What happened?"
6. Next step: request for introduction, pilot or paid test rather than "would you buy?".

Avoid leading questions ("Wouldn't it be great if..."), asking for feature wishlists, or treating
positive feedback as a purchase commitment.

## Synthesizing an interview

1. Store notes/transcripts under `$BIZ_DATA_DIR/customers/interviews/` via an `interview` record.
2. Separate **observations** (what the person actually said/did, with short quotes or pointers) from
   **inferences** (what the team concluded). Label inferences `[INFERENCE]`.
3. Link findings to existing `hypothesis` records by ID; say whether each is supported, contradicted
   or still untested. Do not mark a hypothesis validated from one polite conversation.
4. Identify: problem severity, current spend/workaround, decision-maker, purchase process, next
   concrete step, and any contradiction with founder assumptions.
5. Create follow-up `task` records only when the founder agrees.
6. Minimize personal data: no SIN, health details, payment card numbers or unnecessary contact
   details. Respect consent to record and retention policy.

## Quality check

Are observations and inferences separated? Is every claim traceable to the interview record? Is the
next step a real behavioral test (pilot, paid commitment, data access) rather than a compliment?
