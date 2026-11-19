---
name: "Compact only output from a proven zero exit"
kind: technique
attached_to:
  - {to: approximate-toward-the-cheap-error, as: technique}
---
Compact command output only when a zero exit code is proven: failed stdout and stderr, unknown status, background work and truncated captures pass through unchanged, and an exit code is never inferred from the tool call succeeding.

## Sources
- sources/repos/vincentkoc__tokenjuice.md: src/core/wrap.ts, pre-tool-wrap.ts and docs/framework-integrations.md (unmeasured)

## History
- 2026-11-18 b162: created from a second tokenjuice note; the shrinking never touches the output a failure needs
- 2026-11-19 b169: moved from keep-loaded-context-small to approximate-toward-the-cheap-error (consolidation): compaction that hides output errs toward passing through unknowns, the over-approximation a skipping step needs
