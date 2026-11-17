---
name: Few user-role log entries carried user text, and injected ones were unmarked
kind: finding
attached_to:
  - {to: content-keeps-its-trust-tier, as: evidence+}
---
In one 3516-line agent session log, only 22 of 477 user-role entries carried text; 5 of those 22 were compaction summaries and 3 skill-load prompts. The runtime flag marking synthetic messages was never written to the log.

## Sources
- sources/repos/K9i-0__ccpocket.md: docs/user-message-filter-comparison.md; one session for the per-message counts, no agent version stated

## History
- 2026-11-17 b97: created from the ccpocket repo study
