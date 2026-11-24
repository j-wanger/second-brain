---
name: For one code-completion model, an offline metric correlated r=0.6 with online outcomes, and a two-week A/B test still confirmed the gains
kind: finding
attached_to:
  - {to: stage-harness-change-live, as: mixed}
---
For a code-completion model the authors report a strong offline-online Pearson correlation (r=0.6, p<0.05); a two-week A/B test with about 350,000 suggestions per variant still showed statistically significant gains in all variants.

## Sources
- sources/web/arxiv-2412-16589.md: Sagtani, Mehrotra and Liu (Sourcegraph); code completion, not agents; the number of model pairs behind r=0.6 is not stated; acceptance and persistence are proxy metrics the authors caution about

## History
- 2026-11-24 b183: created; mixed on stage-harness-change-live: a validated offline metric tracked online outcomes, which bears on skipping the live stage, while the change was still confirmed by a live A/B test before shipping
