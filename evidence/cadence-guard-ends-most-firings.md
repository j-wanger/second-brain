---
name: A scheduled report first checks in code whether it is due
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
A scheduled status routine first compares time since its last report with the target, minus jitter slack, and stops with one skip line and no fetches if not due; a closed event checklist then decides post or skip.

## Sources
- sources/repos/anthropics__oncall-kit.md: skills/weather/SKILL.md cadence guard (target minus 2 min) ends most firings at almost no cost; CLAUDE.md rule 16 makes notification gates closed checklists of mechanical events

## History
- 2026-11-17 b114: created from the oncall-kit repo study
