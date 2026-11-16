---
name: Split each surviving fault into reached-but-passed and never-reached
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
When a test does not catch an injected fault, use branch coverage to tell whether the faulted lines ran: ran means a weak assertion, never ran means a missing input. Each points to a different fix.

## Sources
- notes/items/arxiv-org-abs-2608-15188.md: verdict SURVIVED against UNREACHABLE, coverage.py --branch
- notes/items/gh-logic-star-ai-swt-bench.md: SWT-Bench reports the share of gold-fix lines the tests execute beyond the base suite
- notes/items/gh-mizchi-mutator.md: mutator adds a value probe: not reached, not infected, not detected
- notes/items/gh-tarpas-pytest-testmon.md: proposed for planted-bug grading: per-test coverage tells 'never reached the planted bug' from 'reached it but did not assert' (inferred, untested)

## History
- 2026-11-16 b26: created from the Claude-authored tests study
- 2026-11-16 b28: Sources line added, from the SWT-Bench repo
- 2026-11-16 b28: Sources line added, from mutator
- 2026-11-16 b38: Sources line from pytest-testmon
