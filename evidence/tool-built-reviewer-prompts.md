---
name: Build reviewer prompts by tool from fixed fields
kind: technique
attached_to:
  - {to: independent-verifier, as: technique}
---
Have a tool build each reviewer prompt from fixed fields, such as path and stage, so the orchestrator cannot insert its own claims about earlier findings or fixes (proposed, untested).

## Sources
- notes/items/arxiv-org-abs-2611-05094.md: authors' proposal after the reviewer-prompt finding

## History
- 2026-11-16 b62: created, from arXiv 2611.05094
