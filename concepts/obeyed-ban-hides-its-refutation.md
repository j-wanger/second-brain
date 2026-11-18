---
name: An obeyed ban stops producing the evidence against it
aliases: [silence is not confirmation, deployed rule silences counter-evidence]
kind: principle
parent: note-is-a-bet
hubs:
  - {hub: store-fills-with-the-wrong-things, role: primary}
relations:
  - {to: exceptions-retire-by-check, type: supports, why: "a rule with no checked exit stays; a ban also stops the outcomes that could show it should retire"}
status: dropped
demoted_to: obeyed-ban-hides-its-refutation
---
Applied to a learned rule that forbids an action: once agents obey it, the action stops being tried, so the outcomes that could refute the rule stop arriving. Silence after deployment is not confirmation.

## Implementations
- sources/repos/Infini-AI-Lab__hermit.md: the Hermit world-model learner's failure-discipline skill warns that a rule reaching the agents, in the briefing or compiled into a tool, stops the forbidden actions and so the refuting evidence (unmeasured)

## History
- 2026-11-17 b96: created from the Hermit repo; note-is-a-bet says outcomes settle a note, and nothing held that an obeyed ban removes those outcomes
- 2026-11-18 c: demoted to technique obeyed-ban-hides-its-refutation on note-is-a-bet: "Applied to a learned rule that forbids an action": it bounds how note-is-a-bet's "later outcomes settle the bet" works ("silence after deployment is not confirmation") rather than deciding a separate choice.
