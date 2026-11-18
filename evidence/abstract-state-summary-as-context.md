---
name: Carry a short abstract summary of each state, not its raw page
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Compress each observed page state into a 1-2 sentence abstract purpose, built from a screenshot plus the previous state's summary and action, and give later model calls that summary instead of the raw DOM.

## Sources
- sources/repos/parsaalian__autoe2e.md: AutoE2E prompts.py asks for brevity and abstraction over specific details (unmeasured)

## History
- 2026-11-18 b148: created from the AutoE2E repo study
