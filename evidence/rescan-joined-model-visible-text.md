---
name: Rescan the exact model-visible text, joined two ways, before each call
kind: technique
attached_to:
  - {to: keep-private-values-out-of-context, as: technique}
---
Scan exactly the model-visible text as one aggregate, joined with newlines and with no separator, so a multi-line or split key still matches; fail closed on any match, re-checking before every model call and before persisting.

## Sources
- sources/repos/kenn-io__agentsview.md: internal/recall/extract/manager.go and docs/internal/recall-extraction.md (unmeasured)

## History
- 2026-11-17 b134: created from the agentsview repo study
