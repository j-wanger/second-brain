---
name: Run one rule set at every trigger point
kind: technique
attached_to:
  - {to: enforce-advice-at-action-points, as: technique}
---
Run one rule set on save, at pre-commit, in CI, in PR bots and inside the agent's tools, rather than a copy per trigger point, so every moment checks the same definition.

## Sources
- notes/items/factory-ai-using-linters-to-direct-agents.md: Factory's lint plugin and post; the note applies it as one set of scripts for both the builder's stop and CI
- notes/items/peterp-me-articles-personal-software-factories-are-a-waste-of-time.md: one practitioner runs one strict, fast check list locally, where the agent fixes failures, and CI repeats it, so CI failures are rare; a reply puts the checks at task end, not each commit (no numbers)

## History
- 2026-11-16 b35: created from Factory's linters post
- 2026-11-17 b83: Sources line added from the personal-software-factories post
