---
name: "Scoping a nudge's escalation clause fixed a branch-scope confusion"
kind: finding
attached_to:
  - {to: scope-permission-wording, as: evidence+}
---
A nudge eval's done-branch failure came from branch-scope confusion, not missing permission: scoping the nudge's escalation clause took that cell from 30% to 90%.

## Sources
- sources/repos/eous__turnstone-memory.md: one cell; model and run count not stated

## History
- 2026-11-23 b177: created from turnstone-memory note item 43 (measurement lens)
