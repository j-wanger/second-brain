---
name: A noise-gated optimizer raised sealed test scores on two small benchmarks
kind: finding
attached_to:
  - {to: regularize-search-moves, as: evidence+}
---
With validation-only gating and a test split scored once, tau2 airline sealed test rose from 30.0 to 47.5 on 20 tasks, and a skill-package sealed test from 0.556 to 0.667 on 3 tasks.

## Sources
- sources/repos/skillberry-ai__cap-evolve.md: docs/RESULTS.md; the tau2 artifact was not yet committed, the skill test is 3 tasks, and the holdout protocol calls tau2 tasks 30-49 development-exposed

## History
- 2026-11-18 b156: created from the cap-evolve repo study
