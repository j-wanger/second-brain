---
name: Assertions that pass on correct code killed about a fifth of mutants
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: evidence+}
---
LLM assertions kept because they pass on correct code reached mutation scores of about 18-21%, like the test generator's own assertions; the LLM lead was 0-3 points. Passing the reference says little about catching bugs.

## Sources
- notes/items/arxiv-org-abs-2410-21136.md: Table 6; counts only assertions already passing on correct code, regression oracles by construction

## History
- 2026-11-16 b10: created from the LLM-generated oracles paper
