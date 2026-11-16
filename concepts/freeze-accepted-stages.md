---
name: Freeze each accepted stage so a retry redoes only the failing one
aliases: [checkpoint accepted work, stage checkpointing]
kind: pattern
parent: null
hubs:
  - {hub: repeated-mistakes, role: primary}
  - {hub: unchecked-verdicts, role: also}
relations:
  - {to: feedback-names-the-failure, type: bounds, why: "naming the failing stage without freezing passed work recovered nothing in the source's test"}
  - {to: fork-state-per-stage, type: overlaps, why: "shared: check the state after each stage; differs: that idea isolates stages to measure them, this one keeps passed work fixed so a retry starts from it"}
---
In a chained agent pipeline, check each stage when it finishes and freeze it once accepted, so a retry redoes only the stage that failed. One check at the end, even with many retries, may recover nothing.

## Implementations
- notes/items/gh-veriker-admit-only-what-rederives.md: the checkpointing arm accepts and freezes each of four chained stages; on resume the failing check's output is passed back (result in freezing-stages-beat-final-check)

## History
- 2026-11-16 f-b15: created from veriker admit-only-what-rederives (verifier b15: recovering a pipeline by freezing accepted work is a different claim from fork-state-per-stage, which isolates stages to measure them); freezing-stages-beat-final-check moved here as evidence+
