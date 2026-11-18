---
name: Vendor-default reasoning effort differed 8x between models
kind: finding
attached_to:
  - {to: record-harness-version, as: evidence+}
---
Left on each vendor's default reasoning effort, one model produced 49k output tokens per case and another 5.9k on the same 30 cases, 8x apart, so a ranking without the reasoning setting mixes vendor calibration into model quality.

## Sources
- sources/repos/kodustech__kodus-ai.md: evals/scorer/README.md; the harness forces no effort level

## History
- 2026-11-18 b136: created from the kodus-ai repo study
