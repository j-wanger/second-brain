---
name: A user's next move can label an agent's reply
aliases: [implicit feedback, next-state signal, learn from user reactions]
kind: principle
parent: self-correction-needs-external-signal
hubs:
  - {hub: repeated-mistakes, role: primary}
relations: []
status: dropped
demoted_to: user-reactions-as-labels
---
Applied to an agent serving users: what a user does after a reply, moving on or complaining, can be that outside signal, an accept or reject label, so the agent learns a preference no one stated without explicit ratings.

## Implementations
- sources/repos/Human-Agent-Society__reef.md: feedback reports are linked by receipt to the recorded interactions they judge, then turned into weight updates or harness edits (unmeasured)
- sources/repos/OpenHands__critic-rubrics.md: when a user follow-up exists, a judge classifies its timing and one type (correction, direction change, clarification) as sparse outcome supervision for a critic (unmeasured)
- sources/repos/tanjalshukla__HedwigCLI.md: since the host hides approval clicks from hooks, an edit that survives the session is a positive label and one reverted or failing verification a regret (unmeasured)

## History
- 2026-11-17 b95: created from the Reef repo study
- 2026-11-17 b101: refined with the critic-rubrics follow-up rubric; statement unchanged
- 2026-11-17 f-b95: verifier b95 (log 14005): made a child of self-correction-needs-external-signal (the user's next move is the outside signal that picks what the agent learns); statement now says only what it adds; label-free-playbook-gains-vanished attached as evidence- (noisy feedback can pollute what is learned)
- 2026-11-18 b141: label-outcome-by-feedback-phrases (technique) attached from the SkillOpt repo study; statement unchanged
- 2026-11-18 b158: HedwigCLI edit-outcome line added; statement unchanged
- 2026-11-18 c: demoted to technique user-reactions-as-labels on self-correction-needs-external-signal: "Applied to an agent serving users: what a user does after a reply ... can be that outside signal" is a specific source of self-correction-needs-external-signal's "the outside check ... also picks what it learns from".
