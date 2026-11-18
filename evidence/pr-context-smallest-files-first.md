---
name: Budget a PR prompt by admitting full files smallest first
kind: technique
attached_to:
  - {to: assemble-one-shot-prompt-by-part, as: technique}
---
For a review prompt, show a changed file whole only under a per-file size cap, admit full files smallest first under a total budget so the largest drop to patch-only, and cut an oversized patch with a marker.

## Sources
- sources/repos/ironbee-ai__code-review-benchmarks.md: configs/runs.yaml and crbench/prompt.py (unmeasured)

## History
- 2026-11-17 b133: created from the code-review-benchmarks repo study
