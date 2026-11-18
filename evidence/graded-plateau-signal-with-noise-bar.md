---
name: Escalate a plateau signal, counting gains only past a noise bar
kind: technique
attached_to:
  - {to: regularize-search-moves, as: technique}
---
Detect a plateau as a graded signal (ok, warn, paradigm_shift, stop) whose advice is injected verbatim into the optimizer prompt; a gain counts only when it clears a noise bar built from the observations' own stderr.

## Sources
- sources/repos/skillberry-ai__cap-evolve.md: core/cap_evolve/convergence.py; unmeasured

## History
- 2026-11-18 b156: created from the cap-evolve repo study
