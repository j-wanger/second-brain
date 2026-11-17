---
name: Warn when the installed skill differs from the pinned bundled copy
kind: technique
attached_to:
  - {to: check-agent-config-in-code, as: technique}
---
Compare the installed skill file byte for byte with the copy bundled in the pinned tool version, and warn on any mismatch.

## Sources
- notes/items/gh-microsoft-playwright-cli.md: skillCheck.js

## History
- 2026-11-17 b81: created from microsoft/playwright-cli
