---
name: Run the full suite on sampled runs and record what selection would have run
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
On sampled CI runs, execute the full suite while storing what the test selector would have run. Label each miss with the first matching fixed cause, and suggest a rule fix without applying it.

## Sources
- notes/items/gh-pramodbasavarajmenasi-siftwise.md: core/shadow.py; causes budget, new_test, flaky_history, unknown, config_gap, no_link
- notes/items/gh-tach-org-tach.md: tach's impact selection is report-only by default: it prints how many tests could be skipped, needs an opt-in to skip, and the note proposes comparing that with real CI failures first

## History
- 2026-11-16 b38: created from siftwise
- 2026-11-16 b38: Sources line from tach
