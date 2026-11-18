---
name: Self-test graders both ways and ask the CLI which skills it sees
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
A canned bad output must fail every grader criterion and a good one pass every one, and each run first asks the agent CLI to list its skills, so an undiscovered skill cannot pass as no uplift.

## Sources
- sources/repos/trailofbits__skills.md: plugins/writing-lean-proofs/evals/README.md and run.sh; one canary call per run (unmeasured)

## History
- 2026-11-18 b160: created from the trailofbits skills repo study
