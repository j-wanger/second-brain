---
name: A simulated user answers only the question asked and otherwise stonewalls
kind: technique
attached_to:
  - {to: planted-ground-truth, as: technique}
---
A separate cheap model holds the hidden facts and answers only the question asked, never volunteering, otherwise repeating a stonewall line. Each scenario has one deciding fact; any shape the grader checks is stated in the prompt.

## Sources
- sources/repos/affaan-m__ECC.md: docs/gateguard/question-effectiveness.md, user-sim.js (unmeasured)

## History
- 2026-11-17 b110: created from the ECC repo study
