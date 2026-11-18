---
name: "Band a rule judge's probability into block, flag for the human, or clear"
kind: technique
attached_to:
  - {to: grader-surfaces-uncertainty, as: technique}
---
At or above 0.8 a judged rule violation blocks the agent and asks for repair; from 0.5 to 0.8 only the human sees a note, never the agent; below 0.5 nothing happens.

## Sources
- sources/repos/coldteadotai__abide.md: default thresholds in the hook; choice and score questions are first turned into a violation probability (unmeasured)

## History
- 2026-11-17 b119: created from the Abide repo study
