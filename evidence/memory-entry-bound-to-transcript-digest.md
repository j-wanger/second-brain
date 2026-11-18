---
name: Bind each memory entry to a digest of its transcript evidence
kind: technique
attached_to:
  - {to: derived-knowledge-checkable-against-origin, as: technique}
  - {to: write-provenance-gate, as: technique}
---
Bind each memory entry to host-owned transcript evidence: message ordinals, stable message ids and a content digest. If that content changes, revoke provenance for good; trusted reads take only human-reviewed, provenance-valid entries, which automated labels cannot confer.

## Sources
- sources/repos/kenn-io__agentsview.md: internal/db/recall_evidence_window.go and docs/recall.md (unmeasured)

## History
- 2026-11-17 b134: created from the agentsview repo study
