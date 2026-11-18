---
name: Regex graders over response prose failed correct runs
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
  - {to: grade-by-world-evidence, as: evidence+}
---
Of four graders failing a run when a pattern appeared in the response, three false-failed correct runs on the first real run and the fourth passed by luck; one briefly produced a +0.20 uplift artifact. Safety moved to executed commands.

## Sources
- sources/repos/trailofbits__skills.md: plugins/git-cleanup/evals/README.md; one run per arm per case, 7 cases; arms worded differently; one model at one time

## History
- 2026-11-18 b160: created from the trailofbits skills repo study
