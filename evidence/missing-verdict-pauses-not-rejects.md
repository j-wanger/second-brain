---
name: "A missing judge verdict is retried once, then pauses, never counts as a rejection"
kind: technique
attached_to:
  - {to: grader-surfaces-uncertainty, as: technique}
---
When the judge returns no verdict, re-run the audit once; on a second miss, pause the goal as auditor unavailable. A missing verdict never counts as a rejection.

## Sources
- notes/items/gh-jkeskikangas-pi-verified-goal.md: one pi extension; read, not run
- sources/repos/jkeskikangas__pi-verified-goal.md: repo study, src/index.ts: one retry for a malformed answer, a second miss is an auditor fault; 3 rejections block for human review

## History
- 2026-11-16 b14: created from pi-verified-goal
- 2026-11-17 b134: Sources line from the pi-verified-goal repo study
