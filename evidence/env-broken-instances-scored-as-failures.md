---
name: Broken environments scored as agent failures until fixed
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
  - {to: separate-environment-faults, as: evidence+}
---
In one SWE-bench subset, 16 of 25 sphinx instances had broken environments: before the fix 10 failed on environment, 6 failed hidden tests and 0 of 16 passed; each fix exposed the next error.

## Sources
- sources/repos/hyang0129__onlycodes.md: ENV_FIX_LOOP.md; one sweep, baseline arm used as the diagnostic

## History
- 2026-11-17 b131: created from the onlycodes repo study
- 2026-11-19 b169: also attached to separate-environment-faults (consolidation), kept on check-the-scoring-instrument: member of the new idea separate-environment-faults
