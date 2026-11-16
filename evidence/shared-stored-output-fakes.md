---
name: "Build fakes from reusable response builders or stored real outputs"
kind: technique
attached_to:
  - {to: test-model-output-readers-with-real-shapes, as: technique}
---
Test code that reads model output with fakes built by reusable fake-response builders or drawn from a shared corpus of stored real outputs, not strings built inside each test.

## Sources
- notes/items/arxiv-org-abs-2610-04921.md: the best-tested project (mutation score 70.9%) used reusable fake-response builders, against ad hoc mocks in a low scorer; a two-project comparison, not causal

## History
- 2026-11-16 b42: created from the LLM-dependent harness testing paper
