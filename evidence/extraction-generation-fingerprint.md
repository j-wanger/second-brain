---
name: Fingerprint every output-affecting setting as a corpus generation
kind: technique
attached_to:
  - {to: record-harness-version, as: technique}
---
Fingerprint every setting that changes extraction output (model, prompts, segmentation, request shape) as a generation; a change to any of them builds a new corpus instead of mixing outputs, and one generation is active at a time.

## Sources
- sources/repos/kenn-io__agentsview.md: internal/recall/extract/prompts.go and docs/recall.md (unmeasured)

## History
- 2026-11-17 b134: created from the agentsview repo study
