---
name: Chunk runs for a judge by whole transcripts, fragmenting only an over-long one
kind: technique
attached_to:
  - {to: reading-is-a-stage, as: technique}
---
When agent runs exceed a judge's token limit, group whole transcripts into chunks, attaching metadata where it fits; split a single transcript only when it alone is too long, and label each fragment a partial run.

## Sources
- sources/repos/TransluceAI__docent.md: agent_run.py, fragments at token_limit - 50; unmeasured

## History
- 2026-11-17 b107: created from the Docent repo study
