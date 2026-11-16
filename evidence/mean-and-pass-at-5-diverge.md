---
name: Mean resolved rate and pass@5 diverged widely
kind: finding
attached_to:
  - {to: cost-beside-accuracy, as: evidence+}
---
A coding agent's mean resolved rate was 31.1, but its pass@5, solved in any of five runs, was 44.4: a score credited over several tries reads far higher than one try.

## Sources
- notes/items/arxiv-org-abs-2505-20411.md: SWE-rebench Table 1, gpt-4.1

## History
- 2026-11-16 b16: created from SWE-rebench
