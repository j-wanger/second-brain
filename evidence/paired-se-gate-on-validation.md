---
name: Gate on the paired per-task delta beyond k standard errors, on validation only
kind: technique
attached_to:
  - {to: regularize-search-moves, as: technique}
---
Accept a candidate only when its mean per-task delta on the validation split exceeds k times that delta's standard error; refuse to gate on train, and floor the standard error so cross-task spread cannot understate trial noise.

## Sources
- notes/items/gh-skillberry-ai-cap-evolve.md: core/cap_evolve/gate.py paired mode and paired_se_floor; shared by all five search algorithms so the gate cannot be forked; unmeasured
- sources/repos/fullsend-ai__agent-eval-harness.md: the harness's guide runs cap-evolve, which accepts an edit only past k_se standard errors on validation and calls smaller changes indecisive (unmeasured)
- sources/repos/skillberry-ai__cap-evolve.md: core/cap_evolve/gate.py raises if acceptance is gated on any split but val; the paired mode is the default whenever per-task data exists

## History
- 2026-11-16 b23: created from cap-evolve
- 2026-11-17 f-b126: Sources line from the agent-eval-harness repo study, moved from regularize-search-moves (verifier b126, log 17421)
- 2026-11-18 b156: Sources line from the cap-evolve repo study
