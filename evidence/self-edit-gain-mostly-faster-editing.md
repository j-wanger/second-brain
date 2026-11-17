---
name: A self-editing agent's gain came largely from faster editing under a timeout
kind: finding
attached_to:
  - {to: ablation-ladder, as: evidence+}
---
In one run of 15 self-edit iterations, a 50-problem SWE-bench Verified subset rose from 0.17 to 0.51 at roughly flat cost; the authors say a 5-minute timeout depressed the baseline, so much of the gain is faster editing.

## Sources
- notes/items/arxiv-org-abs-2504-15228.md: Table 1 and Section 5.1; one run, no repeated seeds, no ablations; the run cost about $7,000

## History
- 2026-11-16 b67: created from the SICA paper
