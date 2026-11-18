---
name: Hand-kept agent context reached about a quarter of the code's size
status: dropped
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: evidence+}
---
For one 108,000-line codebase over 283 sessions, hand-kept agent context grew to about 26,000 lines (about 24% of code) across an always-loaded constitution, 34 on-demand specs and 19 agent specs. Descriptive; no outcome was compared.

## Sources
- sources/repos/arisvas4__codified-context-infrastructure.md: paper/README.md metrics table; one developer, one project, observational

## History
- 2026-11-17 b115: created from the Codified Context companion repo
- 2026-11-17 f-b115: dropped (verifier b115: a descriptive size total with no outcome compared neither supports nor limits keeping the always-loaded layer small; no idea covers how large hand-kept context grows)
