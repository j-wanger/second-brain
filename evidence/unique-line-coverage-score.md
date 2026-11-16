---
name: Unique line coverage per test is a report column, not an objective
kind: technique
attached_to:
  - {to: selective-repair, as: technique}
---
Run each test alone under coverage and score the lines covered by exactly one test over the project's lines. The score rises when tests merge, so report it beside other measures rather than optimize or delete by it.

## Sources
- notes/items/arxiv-org-abs-2502-06556.md: MultiFileTest Section 5.4 and unique_contribution.py; line coverage only, never branches or mutants; the report-only rule is the note's

## History
- 2026-11-16 b32: created from MultiFileTest
