---
name: "A trap mix built mostly on verbatim recall favoured verbatim memory"
kind: finding
attached_to:
  - {to: close-easier-paths-to-the-goal, as: evidence+}
---
In a memory benchmark's first version, 18 of 22 traps were verbatim recall, favouring a verbatim baseline: hybrid memory's 52/66 vs its 48/66 was not significant (p=0.503), while on the four synthesis traps verbatim scored 0/12 and hybrid 4/12.

## Sources
- sources/repos/iroiro147__dreambench-swe.md: first version, superseded by a 60-trap fold; the synthesis slice is 4 traps; the trap classification comes from the v1 appendix cited in the preregistration, while the synthesis-trap split (verbatim vs hybrid) comes from a model-written design review

## History
- 2026-11-23 b177: created from DreamBench-SWE note item 14 (measurement lens)
- 2026-11-23 f-b177: Sources line corrected (verifier b177, log 23114): the model-written hedge moved from the trap classification, which the v1 appendix gives, to the synthesis-trap split, which the design review gives
