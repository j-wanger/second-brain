---
name: Flaky CI builds came mostly from flaky tests and network
kind: finding
attached_to:
  - {to: error-analysis-before-evaluators, as: evidence+}
---
Flaky build causes: flaky tests 65%, network 15.8%, dependency resolution 6.3%, external environment 4.7%, then a tail under 1.2% each; the usual fix was a rerun.

## Sources
- notes/items/arxiv-org-abs-2602-02307.md: Flaky Builds in GitHub Actions; Java only

## History
- 2026-11-16 b32: created from Flaky Builds in GitHub Actions
