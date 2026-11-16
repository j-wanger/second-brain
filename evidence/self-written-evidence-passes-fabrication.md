---
name: A done-claim check fed by the agent's own log accepts fabrication
kind: finding
attached_to:
  - {to: grade-by-world-evidence, as: evidence+}
---
A stop-time check that accepts a done-claim when a fresh same-session log entry written by the agent shares one content token with it passes a fabricated on-topic line, as the tool's own README states.

## Sources
- notes/items/gh-primefoldtools-andon.md: claim_check_hook.py default log mode (has_fresh_log); read in code, not run

## History
- 2026-11-16 b38: created from Andon
