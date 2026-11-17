---
name: A prompt-optimizer port's lead over upstream changed sign between seeds
kind: finding
attached_to:
  - {to: small-gaps-need-intervals, as: evidence+}
---
A port of a prompt optimizer beat the upstream version by 8.67 points at seed 0 and trailed it by 2.00 at seed 1; the identical frozen seed prompt scored between 36 and 47 of 150 across runs.

## Sources
- sources/repos/Human-Agent-Society__reef.md: recipes/gepa/examples/aime/README.md; two seeds, four runs, 198 metric calls each; the authors call the difference sampling

## History
- 2026-11-17 b95: created from the Reef repo study
