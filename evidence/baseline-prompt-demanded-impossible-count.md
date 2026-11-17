---
name: A baseline's low generation rate came partly from what its prompt demanded
kind: finding
attached_to:
  - {to: ablation-ladder, as: evidence+}
---
Under a mutant-generation baseline asking for as many mutants as the input has lines, GPT-4o returned only 13.91% of the requested mutants on Defects4J, so the baseline's prompt depressed its score.

## Sources
- notes/items/arxiv-org-abs-2603-24560.md: the note's reading of the LLMut baseline in SMART's comparison

## History
- 2026-11-16 b67: created from SMART
