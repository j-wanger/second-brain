---
name: An instruction-following benchmark's checks were mostly scaffold boilerplate
kind: finding
attached_to:
  - {to: no-weighted-composite-score, as: evidence+}
---
Of 6,778 checks, 65% tested scaffold boilerplate (system prompt 2,420, tool schema 1,453, reminders 556) and project-doc rules only 606 (9%), so one pooled score mostly measured boilerplate, not project rules.

## Sources
- notes/items/arxiv-org-abs-2601-10343.md: the note's own count of the released OctoBench dataset

## History
- 2026-11-17 b80: created from OctoBench
