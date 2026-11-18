---
name: A bot status notice read as feedback spent repair passes
kind: finding
attached_to:
  - {to: retry-only-on-the-cause, as: evidence+}
---
In one live issue-to-PR run, a changed bot status notice was taken as new feedback and set off repair passes that changed no code; after filtering such notices, a replay of the captured comments gave one assessment instead of two.

## Sources
- sources/repos/owainlewis__machinist.md: docs/coding-workflows-in-code.md; one task; the replay used simulated agent responses and measured no live token cost or time

## History
- 2026-11-18 b148: created from the Machinist repo study
