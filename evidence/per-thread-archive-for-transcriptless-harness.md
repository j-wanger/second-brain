---
name: Archive each exchange where the harness keeps no transcript
kind: technique
attached_to:
  - {to: persist-state-before-context-loss, as: technique}
---
For providers whose harness keeps no transcript on disk, append each exchange to a per-thread Markdown archive, and tell the agent the folder holds searchable transcripts to recall earlier sessions.

## Sources
- sources/repos/nanocoai__nanoclaw.md: provider-contracts/exchange-archive.ts and container/CLAUDE.md; unmeasured

## History
- 2026-11-18 b143: created from the nanoclaw repo study
