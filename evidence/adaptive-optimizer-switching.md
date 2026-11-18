---
name: Switch optimizers after non-improving slices of a shared budget
kind: technique
attached_to:
  - {to: flat-curve-is-not-convergence, as: technique}
---
Switch optimizers adaptively: give the active engine a bounded evaluation slice, switch to the next after a set number of non-improving slices, share one hard evaluation budget, and always feed the running best forward.

## Sources
- sources/repos/gepa-ai__gepa.md: src/gepa/oa/ensemble.py, patience and min_evals_per_stage; unmeasured apart from switching-optimizer-past-plateau

## History
- 2026-11-17 b127: created from the GEPA repo study
