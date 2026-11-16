---
name: Run deterministic fixers before agent fixers on a CI failure
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
When an automated change fails CI, run cheap deterministic fixers for known failure types first, and hand only the failures they leave to agent fixers.

## Sources
- notes/items/gh-uber-piranha.md: AutoClean stage 2 CI healing, from Uber's post; unmeasured

## History
- 2026-11-16 b39: created from the Piranha study
