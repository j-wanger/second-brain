---
name: "Harness code that reads model output was poorly tested"
kind: finding
attached_to:
  - {to: test-model-output-readers-with-real-shapes, as: evidence+}
---
In ten agent projects, code depending on model output was 22% of lines and 32% of branches; tests covered 44% of its lines and its mean mutation score was 33.6%.

## Sources
- notes/items/arxiv-org-abs-2610-04921.md: ten open-source agent harnesses

## History
- 2026-11-16 b42: created from the LLM-dependent harness testing paper
