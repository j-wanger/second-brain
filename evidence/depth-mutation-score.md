---
name: Normalized mutation score flags tests that run much and assert little
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
Beside kills over all mutants, compute kills over the mutants the suite actually executes; a low value flags tests that run much code but assert little.

## Sources
- notes/items/doi-org-10-1145-2568225-2568271.md: Section 3.6 normalized (depth) score; HSQLDB suites with more coverage killed fewer of the mutants they ran

## History
- 2026-11-16 b11: created from Coverage Is Not Strongly Correlated with Test Suite Effectiveness
