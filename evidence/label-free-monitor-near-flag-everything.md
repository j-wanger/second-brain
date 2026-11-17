---
name: A label-free trace monitor did no better than flagging every run
kind: finding
attached_to:
  - {to: trivial-baseline-beside-skewed-scores, as: evidence+}
---
A model-free monitor (cycle-rate threshold, unique-state minimum, 5+ steps in one state) ranked failing runs at rank-AUROC 0.66 at the 25% checkpoint, but its 85.9% precision where 84% of runs fail is lift 1.02; lift 0.95 on tau2 retail.

## Sources
- notes/items/arxiv-org-abs-2608-23670.md: paper Sec. 4.3 and Appendix H.13; precision 16% on SWE-smith; the paper says small alphabets make it over-trigger

## History
- 2026-11-17 b75: created from the agent-trace automata paper
- 2026-11-17 f-b75: detached from failure-prediction-needs-outcome-labels, which was dropped (verifier b75, log 11546); stays on trivial-baseline-beside-skewed-scores
