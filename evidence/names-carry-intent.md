---
name: Anonymised names cut oracle accuracy
kind: finding
attached_to:
  - {to: checker-sees-intent-not-code, as: evidence+}
---
Replacing test and variable names with placeholders cut LLM oracle accuracy by up to 15.4 points (GPT-4o-mini); names that state behaviour carry intent the oracle uses.

## Sources
- notes/items/arxiv-org-abs-2410-21136.md: Table 2, developer tests from GitBug-Java; Java only

## History
- 2026-11-16 b10: created from the LLM-generated oracles paper
