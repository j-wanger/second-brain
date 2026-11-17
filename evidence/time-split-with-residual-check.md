---
name: Split wall time from recorded durations and report the residual
kind: technique
attached_to:
  - {to: judge-part-changes-by-whole-run, as: technique}
---
Split an agent's wall time per turn into model, tool and test time by summing recorded durations, and report the residual, end-to-end minus the parts, to check the fields still cover wall time after a harness upgrade.

## Sources
- notes/items/gh-uw-syfi-tracelab.md: user_turn_decomposition/analyze.py; durations read directly rather than inferred from timestamps; unmeasured

## History
- 2026-11-16 b47: created from the TraceLab repository study
