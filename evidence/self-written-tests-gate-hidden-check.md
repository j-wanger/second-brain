---
name: Iterate against self-written tests; run hidden tests at the end
kind: technique
attached_to:
  - {to: self-correction-needs-external-signal, as: technique}
---
For code, the agent writes its own unit tests, keeps syntax-valid ones and samples a few, reflects and rewrites against them, and runs the hidden tests only once its own tests pass or the last iteration is reached.

## Sources
- sources/repos/noahshinn__reflexion.md: programming_runs/generators/generator_utils.py, programming_runs/reflexion.py; the main loop requests 1 internal test (unmeasured)

## History
- 2026-11-18 b144: created from the Reflexion repo
