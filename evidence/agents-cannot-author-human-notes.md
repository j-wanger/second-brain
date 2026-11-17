---
name: Agents may reply to human review notes but not create or edit them
kind: technique
attached_to:
  - {to: write-provenance-gate, as: technique}
---
Tag human review notes with user ids; agents can reply to them and delete them but cannot create or edit them, so a note in a human's name was written by that human.

## Sources
- notes/items/gh-modem-dev-hunk.md: reviewCommands.ts and useTerminalReview.ts (unmeasured)

## History
- 2026-11-17 b73: created from the hunk repo study
