---
name: Count cache-hit tokens against the budget at a reduced weight
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
Count prompt-cache-hit input tokens against a session's token cap at a reduced weight (default 0.1), so re-billed history does not exhaust long sessions; billed cost and raw usage are recorded unchanged, with the weight logged.

## Sources
- sources/repos/rsanayei__Sauron.md: core/budgets.py and docs/configuration.md

## History
- 2026-11-18 b153: created from the Sauron repo study
