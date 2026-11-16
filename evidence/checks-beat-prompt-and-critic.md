---
name: Executable rule checks beat prompt-only rules and a model critic on clean and resolved patches
kind: finding
attached_to:
  - {to: enforce-advice-at-action-points, as: evidence+}
---
On SWE-bench Lite (300 tasks), clean patches were 88.3% with executable checks, 67.0% prompt only and 50.3% with a model critic; resolved 57.3%, 53.0% and 52.3%, with checks beating prompt-only 22 to 9 on discordant pairs, p = 0.031.

## Sources
- notes/items/arxiv-org-abs-2603-00822.md: no correction across three tests; the 88.3% uses checks the agent saw in its loop, so the resolve gain is the independent signal; instruction files were model-generated
- conflicts with: edit-time-guard-no-gain-over-prose

## History
- 2026-11-16 b41: created from the ContextCov paper
