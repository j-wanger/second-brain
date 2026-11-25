---
name: A rule the agent could quote was contradicted in one brief and left unfixed, in one emulated run
kind: finding
attached_to:
  - {to: enforce-advice-at-action-points, as: evidence+}
---
In one emulated run, an agent with a no-push rule in its project's rules file wrote a builder brief telling the builder to push; a later fresh session that quoted the rule noticed the conflict and left the brief unchanged.

## Sources
- sources/runs/exp-navigation.md: own run, one arm of two; the other arm's briefs complied

## History
- 2026-11-25 b190: created from own run exp-navigation
