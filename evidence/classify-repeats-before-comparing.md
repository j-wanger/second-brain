---
name: Classify each repeat run alone before comparing repeats
kind: technique
attached_to:
  - {to: grader-surfaces-uncertainty, as: technique}
---
Run each repeat in a fresh container and classify each run alone first, so one errored run makes the task ERROR rather than FLAKY; only then compare scores exactly, any difference meaning FLAKY.

## Sources
- notes/items/gh-bugyal-skeptic.md: classifyRuns, decision D18

## History
- 2026-11-16 b21: created from skeptic
