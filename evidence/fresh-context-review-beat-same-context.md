---
name: Review in a fresh context beat review in the producing context
status: dropped
kind: finding
attached_to:
  - {to: independent-verifier, as: evidence+}
---
Over 360 reviews of 30 artifacts with 150 known errors, review in a fresh context beat review in the producing context, F1 28.6% vs 24.6% (p=0.008), and caught 40% vs 29% of critical errors; absolute F1 stayed under 30%.

## Sources
- sources/repos/SongT-50__ccr.md: README, citing the author's paper; no experiment code or data in the repo; model not stated; the author calls the gains modest; a second same-context review did not help (p=0.11)

## History
- 2026-11-17 b105: created from the ccr repo study
- 2026-11-17 f-b105: dropped (verifier b105, log 15077): the ccr README's 28.6 vs 24.6 is the pre-audit headline the author's later audit cut to a non-significant gap; noted as a Sources line on same-session-second-review-worst
