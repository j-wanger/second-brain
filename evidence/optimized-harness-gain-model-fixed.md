---
name: An automatically optimized harness raised pass rates with the model fixed
kind: finding
attached_to:
  - {to: record-harness-version, as: evidence+}
---
With model and effort fixed, an automatically optimized harness raised one model's pass rates from 27.0% to 40.0%, 17.0% to 25.0% and 52.8% to 62.9%; a stronger model scored 61.0% and 87.6% under it, 57.0% and 86.7% under Codex.

## Sources
- sources/repos/rsi-gear__gear.md: README table; no task counts, seeds or held-out split, and the documented run optimized on the same public tasks

## History
- 2026-11-18 b153: created from the Gear repo study
- 2026-11-18 f-b153: statement corrected (verifier b153, log 20392): the stronger model's baseline was a different harness (Codex), not its own base harness, so its scores are a comparison across harnesses, not a rise with the harness the only change
- 2026-11-18 f-fix-b155: verifier fix-b155 (log 21119): 'with model and effort fixed' restored for the first model, a supported qualifier the f-b153 rewrite dropped; the stronger model's baseline named as Codex
