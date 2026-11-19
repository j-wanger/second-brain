---
name: A 3-exchange repair conversation, then restart, was cheapest
kind: finding
attached_to:
  - {to: reset-context-to-break-fixation, as: evidence+}
---
Capping a repair conversation at 3 exchanges, then restarting from the initial prompt, was best on cost; lengths 5 and 6 kept the fix count but cost more.

## Sources
- notes/items/arxiv-org-abs-2304-00385.md: Section 5.3; one run, 80 bugs

## History
- 2026-11-16 b49: created from ChatRepair
- 2026-11-19 b169: moved from keep-loaded-context-small to reset-context-to-break-fixation (consolidation): restarting a repair conversation from the initial prompt after 3 exchanges was cheapest
