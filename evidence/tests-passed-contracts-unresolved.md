---
name: High test pass rates hid unresolved integration contracts
kind: finding
attached_to:
  - {to: no-weighted-composite-score, as: evidence+}
---
Under one multi-agent protocol, mean test pass rate was 48.0% against 18.8% of dependency arcs resolved; 32 of 190 outcomes passed at least 80% of tests with under half the arcs resolved, 26 of them at zero.

## Sources
- notes/items/arxiv-org-abs-2609-32662.md: AsynCodeBench, Async-Manager-RO, 19 tasks, open-weight models

## History
- 2026-11-16 b66: created from AsynCodeBench
