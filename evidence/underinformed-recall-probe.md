---
name: Ask the model for what it could not produce from what it is shown
kind: technique
attached_to:
  - {to: benchmark-contamination, as: technique}
---
Give the model what the agent may see, or less (no repository, blanked functions, a code prefix), ask for what it should not know, score its match with the hidden answer, and compare exposed with unseen sets.

## Sources
- notes/items/arxiv-org-abs-2506-12286.md: three probes: buggy-file path from repo name and issue, function reproduction, prefix completion

## History
- 2026-11-16 b67: created from The SWE-Bench Illusion
