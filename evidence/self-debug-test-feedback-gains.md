---
name: Execution feedback raised few-shot self-repair, mostly from pass or fail alone
kind: finding
attached_to:
  - {to: self-correction-needs-external-signal, as: evidence+}
  - {to: feedback-names-the-failure, as: evidence+}
---
Greedy self-repair, TransCoder: 80.4 baseline, 89.3 with bare 'code is wrong' feedback, 91.6 with failed unit tests, 92.5 adding self-explanation. MBPP: 72.8, 78.8, 80.6, 80.4. Most of the gain came from bare feedback.

## Sources
- notes/items/arxiv-org-abs-2304-05128.md: Table 2; single-function 2023-era benchmarks

## History
- 2026-11-16 b49: created from Self-Debugging
