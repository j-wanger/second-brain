---
name: Most benchmark timeouts came from short budgets
kind: finding
attached_to:
  - {to: task-hardness-by-spent-budget, as: evidence+}
---
Of 3,048 archived with-skills trials, 358 ended in agent timeout, and 338 of those had budgets under 3,600 s; the authors raised budgets and treat the change as a new, incomparable policy.

## Sources
- sources/repos/benchflow-ai__skillsbench.md: timeout-adjustments/README.md; with-skills trials only, no measurement of pass rates under longer budgets

## History
- 2026-11-17 b116: created from the SkillsBench repo note
