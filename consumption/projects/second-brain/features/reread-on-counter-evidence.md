---
type: feature
name: "Re-read suggested when counter-evidence arrives after sign-off"
project: second-brain
status: built
implemented_in: ["scripts/build.py", "site/template.html"]
governed_by:
  - {concept: memory-fit-for-use, status: partial, how: "An evidence- item created (git time) after the owner signed an idea flags that idea for re-reading in the Atlas; the signed statement stays in force for agents meanwhile.", check: "./sb build"}
  - {concept: propagate-invalidation, status: met, how: "An evidence- item created after a feature was last edited marks that feature STALE on the idea it limits, on every lint run; the Atlas still flags the signed idea for re-reading. The first run found 8 stale feature verdicts; each was re-checked and recorded.", check: "scripts/lint.py"}
  - {concept: note-is-a-bet, status: partial, how: "Later evidence reopens the bet for the owner, but the only outcomes are re-sign or a proposal; there is no disagree or retire state.", check: "none"}
---
The Atlas lists signed-off ideas that gained evidence- items after their sign-off time and suggests a re-read on each sheet, with the counter-evidence linked.

## Gaps
- memory-fit-for-use: the flag is for the owner only; agents still read the signed statement as settled.
- note-is-a-bet: the owner cannot vote an idea down or retire it.

## Wanted demoted ideas
- reverify-memory-by-drift-and-cost (technique on memory-fit-for-use): it decides when a re-check should fire, by drift and cost, where this feature fires on any evidence- regardless of either.

## History
- 2026-11-18 r1: created from the capability re-model (as built)
- 2026-11-22 r: re-checked against counter-evidence pruning-trailed-unpruned-memory (deleting lessons scored below keeping raw history): it argues against retiring by deletion, which this feature does not do; partial stands
- 2026-11-22 r: propagate-invalidation partial to met: lint marks governed features STALE
