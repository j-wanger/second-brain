---
name: Auto-pause failing automations; retry only before work is sent
kind: technique
attached_to:
  - {to: retry-only-on-the-cause, as: technique}
---
Auto-pause an unattended automation after 3 consecutive failed firings, where any failed repository fails the firing; retry a launch only before the first prompt is enqueued, since afterwards a retry could repeat the work.

## Sources
- sources/repos/open-inspect__background-agents.md: packages/control-plane/src/scheduler/failure-service.ts and docs/AUTOMATIONS.md; partial failures never reset the counter (unmeasured)

## History
- 2026-11-18 b146: created from the Open-Inspect repo study
