---
name: The code-only tool's extra cost came from runs that failed anyway
kind: finding
attached_to:
  - {to: agent-writes-programs-over-tools, as: evidence-}
---
On one agent and benchmark, the code-only arm's +14% cost gap shrank to +4% (NS, n=49) on instances every arm passed; the gap came from instances every arm failed, where restricted arms burned more.

## Sources
- sources/repos/hyang0129__onlycodes.md: q3_capability_tie_investigation.md, claude-sonnet-4-6; the note was corrected after review

## History
- 2026-11-17 b131: created from the onlycodes repo study
