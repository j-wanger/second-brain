---
name: Trigger compaction at a share of the real window
kind: technique
attached_to:
  - {to: guard-fails-closed, as: technique}
---
Set the compaction trigger as a fraction of the request model's real context window, not an absolute token count; when the window is unknown, take the fraction of a conservative fallback window, since compacting early costs one summary.

## Sources
- sources/repos/pydantic__pydantic-ai.md: docs/harness/compaction.md; the fallback defaults to 200K; an absolute count is right only for the model it was measured against; unmeasured

## History
- 2026-11-18 b150: created from the Pydantic AI repo study
