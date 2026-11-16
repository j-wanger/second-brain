---
name: A fixed verifier missed more as the checked model grew
kind: finding
attached_to:
  - {to: independent-verifier, as: evidence+}
---
With a fixed gpt-4o-mini verifier, the share of wrong answers it accepted rose with the checked model's size: 0.12 at 0.5B, 0.27 at 1.5B, 0.36 at 3B, 0.52 at 7B, 0.55 at 14B, 0.45 at 32B.

## Sources
- notes/items/arxiv-org-abs-2609-01345.md: sweep_results.json; a stronger maker makes more convincing wrong answers; single seed, 200 to 300 math problems per condition
- notes/items/arxiv-org-abs-2606-26300.md: field report: every verifier is a proxy for intent and must be rebuilt as the policy gets stronger (unmeasured)

## History
- 2026-11-16 b13: created from the cheap-verifier cascade paper
- 2026-11-16 b17: Sources line from The Verification Horizon; statement unchanged
