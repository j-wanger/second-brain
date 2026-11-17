---
name: A rule-compliance judge flagged one in nine compliant answers
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: evidence+}
  - {to: deterministic-baseline-first, as: evidence+}
---
An LLM judge of format-rule compliance called 11.5% of compliant answers violations and missed 0.7% of real violations; many of the rules, such as character limits, were checkable by code.

## Sources
- notes/items/arxiv-org-abs-2605-06353.md: SEQUOR Table 1; GPT-oss-120B sees one answer and one rule

## History
- 2026-11-17 b84: created from SEQUOR
