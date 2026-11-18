---
name: "A user's next move can label an agent's reply"
kind: technique
attached_to:
  - {to: self-correction-needs-external-signal, as: technique}
---
What a user does after a reply, moving on or complaining, can be that outside signal, an accept or reject label, so the agent learns a preference no one stated without explicit ratings.

## Sources
- sources/repos/Human-Agent-Society__reef.md: feedback reports are linked by receipt to the recorded interactions they judge, then turned into weight updates or harness edits (unmeasured)
- sources/repos/OpenHands__critic-rubrics.md: when a user follow-up exists, a judge classifies its timing and one type (correction, direction change, clarification) as sparse outcome supervision for a critic (unmeasured)
- sources/repos/tanjalshukla__HedwigCLI.md: since the host hides approval clicks from hooks, an edit that survives the session is a positive label and one reverted or failing verification a regret (unmeasured)

## History
- 2026-11-18 c: demoted from idea user-reactions-as-labels: "Applied to an agent serving users: what a user does after a reply ... can be that outside signal" is a specific source of self-correction-needs-external-signal's "the outside check ... also picks what it learns from".
