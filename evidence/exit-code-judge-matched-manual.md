---
name: An exit-code judge matched manual inspection on built environments
kind: finding
attached_to:
  - {to: deterministic-baseline-first, as: evidence+}
---
SWE-Factory built valid instances for 337 of 671 issues at $0.047 each, and its exit-code fail-to-pass judge reached F1 0.99 against manual inspection; error-to-pass cases still needed manual checks.

## Sources
- notes/items/gh-deepsoftwareanalytics-swe-factory.md: paper claims, not checked by the note; F1 is on the authors' filtered data and labels
- sources/repos/DeepSoftwareAnalytics__swe-factory.md: README table: 337/671 at 0.047 USD for GPT-4.1-mini; DeepSeek-v3-0324 42.0%, Kimi-K2 47.8%; trials and whether cost is per task not stated

## History
- 2026-11-16 b68: created from SWE-Factory
- 2026-11-17 b91: Sources line added, from the SWE-Factory repository
