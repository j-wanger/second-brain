---
name: Cost and latency figures hid errors behind plausible numbers
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
A latency model fitted on one provider (R² 0.79) reported about 225 s per run where measured GPU time was 1216 s, and a results site counted input tokens only as total tokens through an operator-precedence bug.

## Sources
- notes/items/arxiv-org-abs-2509-09853.md: SWE-Effi; the latency gap is inferred from one data file, and the token bug may not affect the paper's table

## History
- 2026-11-16 b16: created from SWE-Effi
