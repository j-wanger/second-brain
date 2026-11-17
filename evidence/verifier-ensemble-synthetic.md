---
name: Verifiers with independent blind spots cut the floor at k times the cost
kind: finding
attached_to:
  - {to: independent-verifier, as: evidence+}
---
In a synthetic study, an ensemble of verifiers with independent blind regions, rejecting on any dissent, cut the delivered error floor a lot at k times the cost; random oracle audits were cheap but weak.

## Sources
- notes/items/arxiv-org-abs-2609-01345.md: section 7, synthetic only; audits were weak because most landed where the verifier already sees
- sources/repos/AltSlate-Labs__cascade-blindspot.md: experiments/RESULTS.md: floor 0.252 to 0.143 at m=4 for 4.21 calls per query; 40% random audits reached 0.216; 20 seeds; exchange rates are properties of the synthetic geometry

## History
- 2026-11-16 b13: created from the cheap-verifier cascade paper
- 2026-11-17 b87: refined with the cascade-blindspot repo note; statement unchanged
