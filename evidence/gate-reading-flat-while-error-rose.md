---
name: A verifier's own error estimate stayed flat while true error rose
kind: finding
attached_to:
  - {to: independent-verifier, as: evidence+}
---
In a cascade, the verifier-estimated error stayed near 3% while the true delivered error moved up to 32%: a gate's own pass rate cannot show the errors it misses.

## Sources
- notes/items/arxiv-org-abs-2609-01345.md: 7B student, GSM8K, exact-match oracle used only to measure; single seed
- sources/repos/AltSlate-Labs__cascade-blindspot.md: experiments/phase0_real/RESULTS_REAL.md: dashboard 0.027-0.040 over 12 measurements against true error 13% to 32%; one run per arm, 300-problem eval

## History
- 2026-11-16 b13: created from the cheap-verifier cascade paper
- 2026-11-17 b87: refined with the cascade-blindspot repo note; statement unchanged
