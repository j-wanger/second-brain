---
name: Single harness changes shifted cost or quality with the model fixed
aliases: [harness PR regressions]
kind: finding
attached_to:
  - {to: record-harness-version, as: evidence+}
---
With the model fixed, a search-tool rewrite raised tokens 52% at flat resolve rate, a compression fix cut tokens 26%, and a provider-layer change dropped resolve rate 39.4% to 32.5%. Every documented regression passed the harness's own CI.

## Sources
- notes/items/arxiv-org-abs-2607-03691.md: case studies; the CI claim is the authors' with no count; Context Management and LLM Provider changes were the riskiest components, a correlational analysis over n = 34 transitions with hand-mapped components

## History
- 2026-11-16 b10: created from the harness-evolution study
