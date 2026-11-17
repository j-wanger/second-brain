---
name: Hiding observed values from the refiner did not beat unrestricted refinement
kind: finding
attached_to:
  - {to: checker-sees-intent-not-code, as: evidence-}
---
On one vague-requirement service, the anti-adaptation default scored 13.5, 11.3 and 11.3 over 3 repeats; unrestricted refinement scored 15.6, no judge 17.0, no precision layer 12.8, and strengthen_only 7.1.

## Sources
- notes/items/gh-sohailtsm-requirements-as-the-oracle.md: authors' tables, one run per variant, Llama 3.1 8B 4-bit; most deltas sit inside the measured noise

## History
- 2026-11-16 b57: created from requirements-as-the-oracle
