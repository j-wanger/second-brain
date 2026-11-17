---
name: Run linters from the agent's stop hook, with a commit hook as a second layer
kind: technique
attached_to:
  - {to: enforce-advice-at-action-points, as: technique}
---
Run linters from the agent's stop hook, exiting with the code that keeps it working on the printed errors; guard the fix loop with the host's stop-hook-active flag, keep output short, and add a pre-commit hook as a second layer.

## Sources
- notes/items/simonwillison-net-2026-oct-13-geoffrey-huntley.md: Evil Martians' setup, cited in the note

## History
- 2026-11-16 b61: created from Willison's quote of Geoffrey Huntley
