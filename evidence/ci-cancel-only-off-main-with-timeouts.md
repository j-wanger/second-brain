---
name: Cancel in-progress CI only off main, and time-limit every job
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
Let CI cancel superseded in-progress runs only for pull requests, never for main, and give every job a timeout.

## Sources
- notes/items/gh-omnara-ai-omnara.md: .github/workflows/ci.yaml

## History
- 2026-11-16 b37: created from Omnara
