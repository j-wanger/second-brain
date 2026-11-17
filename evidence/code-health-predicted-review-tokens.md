---
name: Healthier surrounding code meant fewer agent review-and-fix tokens
kind: finding
attached_to:
  - {to: passing-code-still-erodes, as: evidence+}
  - {to: code-structure-sets-agent-cost, as: evidence+}
---
Across 465 agent pull requests, each code-health point meant 6.1%, 4.8% and 3.5% fewer review-and-fix tokens for three models, all intervals clear of zero; one model loses significance when its 103 guard-stopped runs are dropped.

## Sources
- notes/items/arxiv-org-abs-2610-21914.md: pre-registered but observational; one proprietary metric whose vendor employs a coauthor; measures cost, not correctness
- notes/items/arxiv-org-abs-2610-21914.md: limit from the same study: adding scored-file size absorbs the health effect (Table 15), held as file-size-absorbed-health-effect

## History
- 2026-11-16 b64: created from the pre-registered CodeHealth token-cost study
- 2026-11-17 f-b64: Sources line records the study's own limit, that file size absorbs the health effect (verifier b64, log 9898)
- 2026-11-17 f-b64: also attached to code-structure-sets-agent-cost as evidence+ (verifier b64, log 9902)
