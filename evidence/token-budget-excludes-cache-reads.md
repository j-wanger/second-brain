---
name: Count a run's token budget without cache reads
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
Count a long run's token budget as input, output and cache-write tokens, not cache reads, which grow with conversation length rather than work done. If usage cannot be read, log once that the cap is unenforced.

## Sources
- sources/repos/asheshgoplani__agent-deck.md: goal manager.py; an unreadable usage figure leaves the cap unenforced (fails open), recorded as a budget_unmeasured event; unmeasured

## History
- 2026-11-17 b115: created from the agent-deck repo study
