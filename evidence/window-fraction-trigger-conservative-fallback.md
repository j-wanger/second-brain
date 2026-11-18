---
name: Trigger compaction at a share of the real window
kind: technique
attached_to:
  - {to: approximate-toward-the-cheap-error, as: technique}
---
Set the compaction trigger as a fraction of the request model's real context window, not an absolute token count; when the window is unknown, take the fraction of a conservative fallback window, since compacting early costs one summary.

## Sources
- sources/repos/pydantic__pydantic-ai.md: docs/harness/compaction.md; the fallback defaults to 200K; an absolute count is right only for the model it was measured against; unmeasured
- sources/repos/thedotmack__claude-mem.md: src/shared/observer-recycle.ts and context-window.ts: a summarizer conversation retires at half its model's own window (400k characters for 200k models) and an unknown window is taken as 131,072 tokens so it retires early; the reactive overflow path stays as a net (unmeasured)

## History
- 2026-11-18 b150: created from the Pydantic AI repo study
- 2026-11-18 f-b150: verifier b150 (log 20022): moved from guard-fails-closed to approximate-toward-the-cheap-error; the source's reason is the relative cost of the two errors, and a trigger falling back to a small window is not a guard that blocks; statement unchanged
- 2026-11-18 f-b159: Sources line from the claude-mem repo study (verifier b159, log 21186): half of the model's own window with a conservative fallback window is this technique; the rival technique retire-long-conversation-at-half-window dropped; statement unchanged
