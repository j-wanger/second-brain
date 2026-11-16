---
name: Assert the weakest property the spec guarantees
kind: technique
attached_to:
  - {to: independent-verifier, as: technique}
---
A generated test asserts the weakest observable property the issue guarantees, and pins exact values only when the issue or docs fix them, so a correct fix is not failed by an over-specific test.

## Sources
- notes/items/arxiv-org-abs-2609-09133.md: ExecCritic test-writing prompt
- notes/items/latent-space-reading-end-swe-bench-verified.md: listed as a direction for later benchmarks: graders that accept any reasonable design choice, judging whether a maintainer would merge the change (unmeasured)

## History
- 2026-11-16 f4: added from a miss found by verifier b4
- 2026-11-16 b9: Sources line from the SWE-bench Verified retirement writeup; statement unchanged
