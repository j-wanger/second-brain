---
name: File size, not the health score, carried agent review cost
kind: finding
attached_to:
  - {to: passing-code-still-erodes, as: evidence-}
  - {to: code-structure-sets-agent-cost, as: evidence-}
---
Adding scored-file size to the model absorbs the code-health effect on review tokens; the median scored file is 2,146 lines in the unhealthy tier and 128 in the healthy tier.

## Sources
- notes/items/arxiv-org-abs-2610-21914.md: exploratory analysis (Table 15)

## History
- 2026-11-16 b64: created from the pre-registered CodeHealth token-cost study
- 2026-11-17 f-b64: detached from keep-loaded-context-small (verifier b64, log 9899): file size a reviewer reads per task is not context loaded every turn; now evidence- on passing-code-still-erodes and evidence+ on code-structure-sets-agent-cost
- 2026-11-17 f-fix-b67: on code-structure-sets-agent-cost changed from evidence+ to evidence- (verifier fix-b67, log 10938), as verifier b64 (log 9899) asked: the size result is the limit beside the health-score finding; statement unchanged
