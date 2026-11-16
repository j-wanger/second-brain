---
name: Warning the oracle that code may be buggy did not help
kind: finding
attached_to:
  - {to: checker-sees-intent-not-code, as: evidence+}
---
Two prompt fixes, summarising the method first and warning that the code might be buggy, did not change the pattern; the model still judged from the implementation.

## Sources
- notes/items/arxiv-org-abs-2410-21136.md: Section 5.4

## History
- 2026-11-16 b10: created from the LLM-generated oracles paper
