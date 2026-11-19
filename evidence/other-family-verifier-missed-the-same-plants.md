---
name: Verifier runs from another model family missed the same subtle plants
kind: finding
attached_to:
  - {to: independent-verifier, as: evidence+}
---
Two verifier runs from another model family caught 13 and 14 of 20 subtle planted errors (mean 0.675) against 0.713 for same-family runs; neither caught any of the 4 plants all four same-family runs missed.

## Sources
- sources/runs/exp-verifier-cross-family.md: own run, preregistered; one batch, two other-family runs; nobody has checked that the 4 plants all six runs missed are visible from the store and sources, so the ceiling may be 16 of 20

## History
- 2026-11-18 b167: created from own run exp-verifier-cross-family
- 2026-11-19 f-owner: detached from failures-correlate-across-models (owner ruling 2026-11-19; verifier b167, log 22374): exp-verifier-lenses caught 3 of the 4 shared misses with explicit checks, so the shared misses came from the verifier brief, not correlated model failures; independent-verifier attachment kept
