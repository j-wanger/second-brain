---
name: Package steering needed the package's name in context
kind: finding
attached_to:
  - {to: untrusted-input-cannot-choose-actions, as: evidence+}
---
Plain, concatenated or labelled package names in a Skill kept targeted rates high; a partial hint lowered them, and omitting the name or giving only initials gave 0%.

## Sources
- notes/items/arxiv-org-abs-2605-09594.md: Sec. VII-A explicitness ablation; same small-model single-shot setup; the note infers an output-side allowlist check follows

## History
- 2026-11-16 b67: created from Trust Me, Import This
