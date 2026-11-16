---
name: A prompt line forbidding duplicate output did not stop duplicates
kind: finding
attached_to:
  - {to: enforce-advice-at-action-points, as: evidence+}
---
A mutation prompt that said "Prohibit generating the exact same mutants" still produced 7-10% duplicates; rule-based tools produced 0%.

## Sources
- notes/items/arxiv-org-abs-2406-09843.md: Sec. 2.2.2 and Table 4; Java only, older models

## History
- 2026-11-16 b16: created from the LLM-versus-rule mutation study
