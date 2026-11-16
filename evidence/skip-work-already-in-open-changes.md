---
name: Check open changes before starting a finding
kind: technique
attached_to:
  - {to: parallel-tasks-collide-in-shared-files, as: technique}
---
Before an agent works a finding from a shared list, it reads the open pull requests and skips findings already being fixed, so two parallel changes do not cut the same file.

## Sources
- notes/items/ona-com-stories-knip-automation.md: Ona's daily dead-code pipeline; unmeasured

## History
- 2026-11-16 b40: created from Ona's Knip automation post
