---
name: A code tool saved input by cutting the largest outputs, not the typical one
kind: finding
attached_to:
  - {to: agent-writes-programs-over-tools, as: evidence+}
---
Under a code-execution tool, one agent's per-call output median rose while its p99 fell from the 40 154-character cap to 16 736, so input savings came from a thinner tail, not compression.

## Sources
- sources/repos/hyang0129__onlycodes.md: q2_token_gap_investigation.md; not in every cell (another cell's p99 rose); for one agent more rounds outweighed the per-call gain

## History
- 2026-11-17 b131: created from the onlycodes repo study
