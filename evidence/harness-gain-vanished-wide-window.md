---
name: The harness package's gain vanished at a wide window on two of three benchmarks
kind: finding
attached_to:
  - {to: judge-context-handling-at-tight-windows, as: evidence+}
  - {to: learn-the-context-policy, as: evidence+}
---
At a 262,144-token window the same harness package's gain disappeared on two benchmarks (-0.3 pp, interval [-4.5, +3.9]) while a third kept a gain: the benefit was a context-pressure effect.

## Sources
- notes/items/arxiv-org-abs-2608-26218.md: Section 5; same single-run, not-ablated design
- sources/repos/sydches__yuj.md: repo study of paper/README.md; at 262,144 tokens 102 vs 101 on Verified and 101 vs 99 on Pro

## History
- 2026-11-16 b54: created from Same Model, Different Harness
- 2026-11-16 f-b54: renamed (verifier b54, log 8129): the package bundled the view, the stall detector and command safeguards and was never ablated
- 2026-11-18 b158: Sources line from the Yuj repo study, and attached to judge-context-handling-at-tight-windows as evidence+; statement unchanged
