---
name: A base-pass regression gate is empty where no test passes stably at base
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
In one bug-fixing benchmark, 17 of 100 tasks had an empty list of base passes, because their visible suite reports one aggregate unit that already fails at the base commit, so breaking their suite was not penalised.

## Sources
- sources/repos/facebookresearch__swe-sweep.md: tasks/README.md, a stated limitation of the port; how often agents exploit it is not measured

## History
- 2026-11-17 b125: created from the SWE-sweep repo study
