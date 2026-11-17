---
name: A per-task file-role list cut extra edits and doubled clean patches
kind: finding
attached_to:
  - {to: give-the-located-target, as: evidence+}
---
With a prompt-only list of editable, inspect-only, required and protected files, selection F1 rose from 0.440 to 0.682, extra edits fell from 56 to 22, required test evidence rose from 11/40 to 26/40, strict acceptable patches from 9/40 to 18/40.

## Sources
- notes/items/arxiv-org-abs-2611-01265.md: one repo, one agent, one run per condition, no paired test; the list also hands over candidate files

## History
- 2026-11-16 b52: created from the boundary-contracts pilot
