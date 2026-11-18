---
name: A batch tool runs several independent tool calls in one turn
kind: technique
attached_to:
  - {to: agent-writes-programs-over-tools, as: technique}
---
Offer a batch tool that runs 1-25 independent tool calls in parallel in one model turn, partial failures not stopping the rest, with no nesting and no ordering guarantee.

## Sources
- sources/repos/kenneth-ge__opencode-context-engineering.md: batch.txt and batch.ts; the description's 2-5x efficiency claim has no source in the repo (unmeasured)

## History
- 2026-11-18 b135: created from the opencode-context-engineering repo study
