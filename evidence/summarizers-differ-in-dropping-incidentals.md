---
name: Summarizers differed in whether they kept incidental facts
kind: finding
attached_to:
  - {to: persist-state-before-context-loss, as: evidence+}
---
Under one compaction, two open summarizers dropped nearly all planted incidental facts (0% and 2-3% survival), while a frontier one kept 99-100% at 45k filler and about 86% at 150k. Size, provider, budget and price are confounded.

## Sources
- sources/repos/alanaqrawi__guardrail-survival-under-compaction.md: stress probe; single generation per input; no general cheap-versus-frontier law claimed

## History
- 2026-11-17 b111: created from the guardrail-survival reproduction repo
