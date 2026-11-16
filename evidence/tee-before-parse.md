---
name: Archive every output byte before parsing
aliases: [tee before parse, exact prompt archived]
kind: technique
attached_to:
  - {to: derived-knowledge-checkable-against-origin, as: technique}
---
Write every output byte to an archive before parsing it, one file per attempt, and keep the exact prompt sent plus an event log of stalls and retries, so a parsed verdict can be checked against what was said.

## Sources
- notes/items/gh-umputun-revmux.md: revmux's archive package
- notes/items/arxiv-org-abs-2610-21244.md: every reflection prompt and response is written to disk with its sha256 before dispatch; a proposer exception latches an abort so a paid call is not re-sent

## History
- 2026-11-16 b8: created from revmux
- 2026-11-16 b18: Sources line from System1-Arena; statement unchanged
