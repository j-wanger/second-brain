---
name: A hardened grader port changed what the score means
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
Porting a benchmark's graders changed the tasks, so headline numbers were not like for like: in one task the speedup bar fell from 5,000x to 500x while the timed region grew.

## Sources
- notes/items/preferencemodel-com-blog-terminal-bench-4-is-saturated.md: Terminal Bench 4 port, vf2 scoring script; results from one model and one agent on the authors' machines

## History
- 2026-11-16 b29: created from the Terminal Bench 4 audit post
- 2026-11-16 f-b29: re-attached from record-harness-version to check-the-scoring-instrument (verifier b29, log 3734): a grader port changes the scoring tool, not the agent harness; it sits beside pin-metric-tool-version
