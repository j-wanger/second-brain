---
name: Reads before first edit differed by repository
kind: finding
attached_to:
  - {to: code-structure-sets-agent-cost, as: evidence+}
---
Over ten scenarios per repository and two runs, a control repository needed 9.5 median reads before the first edit at 1.05x excess reads; a sandbox platform needed 36-41, met 5 of 10, at 1.4x reads and 2.8x dollars.

## Sources
- sources/repos/perplexityai__SPACE.md: references/method.md reference values; reads varied by up to 2x between runs of one scenario

## History
- 2026-11-18 b148: created from the SPACE repo study
