---
name: Provider route and sampling settings moved the mean score
kind: finding
attached_to:
  - {to: record-harness-version, as: evidence+}
---
The same model scored 0.833 via one provider and 0.840 via another over 90 repeats each (t = 2.51, p = 0.013), and temperature 0 with a seed moved its mean on another benchmark from 0.55 to 0.59.

## Sources
- notes/items/arxiv-org-abs-2410-03492.md: Blackwell et al., GPT-3.5T only, spatial-reasoning benchmarks

## History
- 2026-11-16 b16: created from the benchmark-nondeterminism study
