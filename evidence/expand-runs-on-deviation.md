---
name: Add eval repeats only when the first look deviates
kind: technique
attached_to:
  - {to: stop-repeats-on-the-decision, as: technique}
---
Run each eval case once as a cheap first look, and add more runs (default 2) only when a grader failed, so extra repeats are spent only where a deviation appeared.

## Sources
- sources/repos/jameskomo__config-drift-checker.md: tools/eval-shim.mjs and the user guide's runs and expand_on_deviation settings (unmeasured)

## History
- 2026-11-17 b133: created from the config-drift-checker repo study
- 2026-11-18 f-b133: moved from small-gaps-need-intervals to its child stop-repeats-on-the-decision, which states this curtailment rule more specifically (verifier b133, log 18339)
