---
name: Share one paid-send budget across every resend path
kind: technique
attached_to:
  - {to: retry-only-on-the-cause, as: technique}
---
Give each model batch a budget of 2 paid sends shared by every path that can resend it (retry loop, transport resume, stall resume), so an ambiguous failure gets one resend and no batch is paid for three times.

## Sources
- sources/repos/thedotmack__claude-mem.md: src/services/worker/paid-send-budget.ts; one resend allowed only because the first send may not have run (unmeasured)

## History
- 2026-11-18 b159: created from the claude-mem repo study
