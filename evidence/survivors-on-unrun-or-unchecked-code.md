---
name: "Surviving mutants sat on code no test ran or no test checked"
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: evidence+}
  - {to: test-model-output-readers-with-real-shapes, as: evidence+}
---
Of surviving mutants in code depending on model output, 38.4% sat on code no test runs and 25.9% on code tests run but never check, so coverage overstates protection.

## Sources
- notes/items/arxiv-org-abs-2610-04921.md: ten agent projects

## History
- 2026-11-16 b42: created from the LLM-dependent harness testing paper
