---
name: Generate the doc index from summary front matter and fail CI on drift
kind: technique
attached_to:
  - {to: small-always-loaded-layer, as: technique}
---
Build the always-loaded file's doc index from each doc's summary front matter with a generated section, and have a lint check fail in CI when the rendered index no longer matches the summaries.

## Sources
- sources/repos/jeduden__mdsmith.md: the catalog directive in CLAUDE.md and the MDS019 drift diagnostic (unmeasured)

## History
- 2026-11-17 b133: created from the mdsmith repo study
