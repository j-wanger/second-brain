---
name: Denying whole reads of large files cut cost only above a size floor
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: evidence+}
  - {to: keep-loaded-context-small, as: evidence-}
  - {to: judge-part-changes-by-whole-run, as: evidence+}
---
Denying whole-file reads at 32 KB or more cut cost on a 49 KB file 38% (Sonnet) and 30% (Opus), answers all correct, 3 and 2 runs; below the floor it changed 0-1%; with no floor Opus cost 20% more.

## Sources
- notes/items/gh-thedotmack-claude-mem.md: read-gate eval, gate ON vs OFF in real sessions, regex or tool-use graders; measures cost of one gate, not task quality

## History
- 2026-11-16 b61: created from claude-mem
- 2026-11-16 f-b61: also attached as evidence- to keep-loaded-context-small (verifier b61, log 9359): the no-floor arm made keeping content out of context cost more
