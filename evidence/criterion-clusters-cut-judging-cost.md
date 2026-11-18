---
name: Larger evidence-sharing clusters cut judging cost at equal quality
kind: finding
attached_to:
  - {to: batch-judgments-by-shared-evidence, as: evidence+}
---
On 98 high-rubric criteria, raising the cap on criteria clustered by shared evidence from 6 to 12 gave identical quality at 28% lower cost and 39% fewer tokens.

## Sources
- sources/repos/rsanayei__Sauron.md: clustering.py comment; one comparison, model not stated; rubrics of 100-200+ criteria should re-test larger caps

## History
- 2026-11-18 b153: created from the Sauron repo study
