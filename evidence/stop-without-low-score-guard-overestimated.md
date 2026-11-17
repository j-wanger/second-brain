---
name: Without a near-zero guard, a stopping rule stopped early and overestimated
kind: finding
attached_to:
  - {to: stop-repeats-on-the-decision, as: evidence+}
---
At 1% true performance with no conservatism (c=1), the stopping rule fired after 120 trials with an estimate of 0.027; at c=10 it used 1920 trials, and higher c gave estimates of 0.007-0.008.

## Sources
- sources/repos/UKGovernmentBEIS__optstop.md: paper/validation/validation_notes.md; synthetic binary data, single data seed (later seeds showed non-monotonic behaviour at high c); threshold set to 0.1, not the package default

## History
- 2026-11-17 b107: created from the optstop repo study
