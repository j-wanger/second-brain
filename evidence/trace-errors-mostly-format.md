---
status: dropped
dropped_why: "verifier b76 (log 11685): attached to the nearest idea under a store_gap; error mix kept as a Sources detail on trace-judges-localize-poorly"
name: "Formatting and instruction slips were the largest share of trace errors"
kind: finding
attached_to:
  - {to: error-analysis-before-evaluators, as: evidence+}
---
Of 841 errors annotated across 148 agent traces, 42% were formatting or instruction non-compliance.

## Sources
- notes/items/arxiv-org-abs-2505-08638.md: TRAIL, Section 4; errors were partly caused on purpose with output limits, on older agents and models

## History
- 2026-11-17 b76: created from TRAIL
- 2026-11-17 f-b76: dropped (verifier b76, log 11685): an error mix from partly induced traces does not test error-analysis-before-evaluators; answers-code-reads-go-through-typed-tools checked, but the 42% joins instruction non-compliance with format slips, so the count moved to the TRAIL Sources line of trace-judges-localize-poorly
