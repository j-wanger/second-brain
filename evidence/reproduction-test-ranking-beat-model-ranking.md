---
name: Ranking patches by a generated reproduction test beat model ranking (secondhand)
kind: finding
attached_to:
  - {to: coverage-then-selection, as: evidence+}
---
Secondhand: on 300 SWE-bench Lite issues, ranking five candidate patches with an independently generated reproduction test resolved 28.33%, against 23.33% for model ranking without it and 22.28% for random selection.

## Sources
- sources/repos/narumiruna__pi-extensions.md: the repo's evidence catalog on MASAI; no same-model equal-budget single-agent or best-of-five control

## History
- 2026-11-18 b143: created from the pi-extensions repo study
