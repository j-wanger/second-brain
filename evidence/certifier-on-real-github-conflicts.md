---
name: "A conflict certifier on real GitHub conflicts was mostly inconclusive"
kind: finding
attached_to:
  - {to: checker-sees-intent-not-code, as: evidence+}
---
On 22 naturally occurring test conflicts from GitHub, a split conflict certifier returned 9 conflict verdicts, 8 with Lean certificates, and 0.545 inconclusive; on 187 VERINA tasks its generated specs were proven equivalent to human references 96.3% of the time.

## Sources
- sources/repos/prmbiy__specguard.md: README and RESULTS.md; 22 human-vetted conflicts with one model; full counts in the paper

## History
- 2026-11-18 b149: created from the SpecGuard repo study
