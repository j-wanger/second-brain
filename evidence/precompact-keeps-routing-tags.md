---
name: Tell the summarizer which tags must survive compaction, then remind after it
kind: technique
attached_to:
  - {to: persist-state-before-context-loss, as: technique}
---
A pre-compaction hook tells the summarizer that message content may be summarized but the routing XML tags and attributes must remain, and ends with a delivery reminder; providers without such a hook re-inject the same sentences after compaction.

## Sources
- sources/repos/nanocoai__nanoclaw.md: compact-instructions.ts; unmeasured

## History
- 2026-11-18 b143: created from the nanoclaw repo study
