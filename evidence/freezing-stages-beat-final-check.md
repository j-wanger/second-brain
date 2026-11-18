---
name: Freezing each accepted stage recovered what a final check could not
kind: finding
attached_to:
  - {to: freeze-accepted-stages, as: evidence+}
  - {to: feedback-names-the-failure, as: evidence-}
---
On four chained stages, one final check with 12 retries recovered 0 of 150 runs, and naming the failing stage also recovered 0 of 150; accepting and freezing each stage recovered 73 of 150.

## Sources
- notes/items/gh-veriker-admit-only-what-rederives.md: toy tasks, mostly one small model

## History
- 2026-11-16 b15: created from veriker admit-only-what-rederives
- 2026-11-16 f-b15: evidence+ moved from fork-state-per-stage to the new idea freeze-accepted-stages (verifier b15: fork-state-per-stage is about isolating stages for measurement, not recovering a pipeline); evidence- on feedback-names-the-failure kept
- 2026-11-18 b162: Sources line from a second note on the same repo; statement unchanged
- 2026-11-18 f-b162: verifier b162 (log 21487): sources/repos/veriker__admit-only-what-rederives.md line removed: notes/items/gh-veriker-admit-only-what-rederives.md already sources the same 0/150, 0/150, 73/150 result; a second study of one repository, or a paper and its own repo, is not a second source; statement unchanged
