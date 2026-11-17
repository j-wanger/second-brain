---
name: "Without contract rules a test generator gained half and broke contracts more"
kind: finding
attached_to:
  - {to: test-model-output-readers-with-real-shapes, as: evidence+}
---
Removing contract support halved a test generator's coverage gain on model-output code, and false positives were 14% with it against 25% without; the false positives were fixtures that broke production contracts.

## Sources
- notes/items/arxiv-org-abs-2610-04921.md: authors ran the evaluation and judged matches by hand

## History
- 2026-11-16 b42: created from the LLM-dependent harness testing paper
- 2026-11-16 b42: bug-finding results from the same source added
- 2026-11-16 f-b42: past-bug Sources line removed (verifier b42, log 5987): it measures the whole generator, not contract support; now its own finding contract-test-generator-found-past-bugs
