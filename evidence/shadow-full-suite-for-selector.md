---
name: Run the full suite on sampled runs and record what selection would have run
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
On sampled CI runs, execute the full suite while storing what the test selector would have run. Label each miss with the first matching fixed cause, and suggest a rule fix without applying it.

## Sources
- notes/items/gh-pramodbasavarajmenasi-siftwise.md: core/shadow.py; causes budget, new_test, flaky_history, unknown, config_gap, no_link

## History
- 2026-11-16 b38: created from siftwise
- 2026-11-16 b38: Sources line from tach
- 2026-11-16 f-b38: tach Sources line removed (verifier b38, log 5271): tach prints a skip count and runs no full suite while recording selections; now a counted Implementations line on measure-checker-on-a-panel
