---
name: Feeding surviving mutants back raised generated tests' kill rate
kind: finding
attached_to:
  - {to: feedback-names-the-failure, as: evidence+}
---
Feeding surviving mutants back to a test-writing model raised HumanEval mutation score from 85.2% to 93.6% for one model and 76.8% to 89.1% for another, over refining alone; on 1710 real student bugs it detected 93.2% against 86.4%.

## Sources
- notes/items/arxiv-org-abs-2308-16557.md: MuTAP Tables 2 and 3, llama-2-chat and Codex; Pynguin scored 65.9% and 67.5%; 2023 models, tiny Python functions with about 7 mutants each, prompt wording not ablated
- notes/items/arxiv-org-abs-2308-16557.md: Section 5.5: mutant order made no significant difference, and many survivors died from tests written for other survivors (3.6 survivors per task on HumanEval, 1.8 on Refactory)

## History
- 2026-11-16 b54: created from MuTAP
