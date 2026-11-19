---
name: Cap shell output per stream and per line
kind: technique
attached_to:
  - {to: tool-output-states-its-limits, as: technique}
---
Cap each shell output stream at a character limit (50_000) and each line at a smaller one (2_000), adding a truncation marker and a note telling the agent the limit was hit.

## Sources
- sources/repos/microsoft__SWE-Edit.md: src/sweedit/tools/execute_bash.py, MAX_OUTPUT_CHARS and MAX_LINE_LENGTH (unmeasured)

## History
- 2026-11-18 b141: created from the SWE-Edit repo study; a per-line cap is what the stored per-response caps lack, the gap behind unbounded-tool-line-inflated-tokens
- 2026-11-19 b169: moved from keep-loaded-context-small to tool-output-states-its-limits (consolidation): output cap adds a note that the limit was hit
