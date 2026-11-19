---
name: Budget prompt examples by keeping the shortest near-duplicate
kind: technique
attached_to:
  - {to: assemble-one-shot-prompt-by-part, as: technique}
---
When too many usage examples qualify for a prompt, group near-duplicates and keep the shortest from each group, after trimming each to a maximum length.

## Sources
- notes/items/gh-githubnext-testpilot.md: snippetHelper.ts in TestPilot (unmeasured)

## History
- 2026-11-16 b57: created from the TestPilot repo study
- 2026-11-19 b169: moved from keep-loaded-context-small to assemble-one-shot-prompt-by-part (consolidation): budgets the examples part of one prompt
