---
name: A synthesizer subagent keeps reviewer output out of the root context
kind: technique
attached_to:
  - {to: fan-out-only-for-separable-work, as: technique}
---
An intermediate synthesizer subagent spawns the reviewers in parallel, deduplicates and grades their findings, writes the report to a file and returns one short message with its path, so raw reviewer output never enters the root conversation.

## Sources
- sources/repos/google__elephant-goldfish-model.md: skills/egm-review-loop/SKILL.md and agents/synthesizer.md; unmeasured

## History
- 2026-11-17 b129: created from the Elephant-Goldfish repo study
