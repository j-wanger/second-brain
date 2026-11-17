---
name: Training on verifier-accepted outputs floored higher than on corrections
kind: finding
attached_to:
  - {to: self-correction-needs-external-signal, as: evidence+}
---
In a synthetic cascade loop, self-training on verifier-accepted outputs ended with higher user-facing error than training on corrections of rejects, 0.296 against 0.249; both stayed below the predicted 0.334 floor.

## Sources
- sources/repos/AltSlate-Labs__cascade-blindspot.md: experiments/RESULTS.md, H3; synthetic only, 20 seeds, 8 rounds; an earlier rises-over-rounds claim in the same file is marked corrected; the predicted above-anchor regime was not observed

## History
- 2026-11-17 b87: created from the cascade-blindspot repo note
