---
name: A done-claim check fed by the agent's own log accepts fabrication
kind: finding
attached_to:
  - {to: grade-by-world-evidence, as: evidence+}
---
A stop-time check that accepts a done-claim when a fresh same-session log entry written by the agent shares one content token with it passes a fabricated on-topic line, as the tool's own README states.

## Sources
- notes/items/gh-primefoldtools-andon.md: claim_check_hook.py default log mode (has_fresh_log); read in code, not run
- sources/repos/PrimeFoldTools__Andon.md: claim_check_hook.py log mode, a 15-minute freshness window, one shared content token and same-session entries only

## History
- 2026-11-16 b38: created from Andon
- 2026-11-17 b102: Sources line from the Andon repo study
