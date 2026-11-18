---
name: Route by Thompson sampling over decayed per-category Beta posteriors
kind: technique
attached_to:
  - {to: match-compute-to-difficulty, as: technique}
---
Keep a Beta posterior per task category and model, updated from verified pass or fail, with a decay that discounts old results as models drift. Per task, sample each model's success, subtract lambda times its cost, and take the highest.

## Sources
- sources/repos/loversky02__Agent-as-a-Router.md: src/experience.py SQLite stats with decay; src/policies.py samples betavariate minus lmbda times cost; run_drift.py compares decay 1.0 and 0.9

## History
- 2026-11-18 b139: created from the Agent-as-a-Router re-implementation repo study
