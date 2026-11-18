---
name: A gated self-edit loop gained on a small fixed set
kind: finding
attached_to:
  - {to: select-changes-with-the-deployed-agent, as: evidence+}
---
A loop keeping an agent's own tool edits only when tests passed and the benchmark did not regress accepted 4 of 15; resolution rose 12% to 60%, generation 28% to 80%, on a fixed 10-instance set, possibly overfit.

## Sources
- sources/repos/pepealonso95__TDAD.md: paper.tex auto-improvement loop table; 0% regression throughout; the same 10 instances every iteration, so overfitting cannot be ruled out; one quantized local model

## History
- 2026-11-18 f-b148: created from the TDAD repo study (verifier b148 missed item): the loop's overall measured result was held only as counts on short-skill-raised-resolution's Sources line
