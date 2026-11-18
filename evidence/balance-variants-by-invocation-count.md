---
name: Pick the least-run variant for live A/B experiments
kind: technique
attached_to:
  - {to: select-changes-with-the-deployed-agent, as: technique}
---
Run A/B experiments on prompt wording, model or sub-agent delegation inside the scheduled production runs: each run picks the variant with the lowest invocation count, ties broken at random, or by weight, with counts kept in a state file.

## Sources
- sources/repos/github__gh-aw.md: pick_experiment.cjs and the experiments doc; read, not run

## History
- 2026-11-17 b128: created from the gh-aw repo study
