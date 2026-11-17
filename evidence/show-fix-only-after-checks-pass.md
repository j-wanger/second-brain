---
name: Show a machine-made fix to a person only after build, lint and tests pass
kind: technique
attached_to:
  - {to: review-only-the-anomalies, as: technique}
---
A generated patch is shown only if it passes build, lint and tests, or a reviewer explicitly asks for it; patches that fail the checks are discarded silently.

## Sources
- notes/items/arxiv-org-abs-2507-13499.md: MetaMateCR funnel, section IV-B1

## History
- 2026-11-16 b50: created from MetaMateCR
