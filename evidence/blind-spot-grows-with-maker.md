---
name: A fixed verifier missed more as the checked model grew
kind: finding
attached_to:
  - {to: independent-verifier, as: evidence+}
---
With a fixed gpt-4o-mini verifier, the share of wrong answers it accepted rose with the checked model's size: 0.12 at 0.5B, 0.27 at 1.5B, 0.36 at 3B, 0.52 at 7B, 0.55 at 14B, 0.45 at 32B.

## Sources
- notes/items/arxiv-org-abs-2609-01345.md: sweep_results.json; a stronger maker makes more convincing wrong answers; single seed, 200 to 300 math problems per condition
- sources/repos/AltSlate-Labs__cascade-blindspot.md: repo study of the paper's code: 95% Wilson intervals over n of about 70-170 wrong answers; the top three sizes form a plateau within noise; the README states the range as 0.5B to 32B, the paper puts 0.55 at 14B

## History
- 2026-11-16 b13: created from the cheap-verifier cascade paper
- 2026-11-16 b17: Sources line from The Verification Horizon; statement unchanged
- 2026-11-16 f-b17: The Verification Horizon Sources line removed (verifier b17: an unmeasured claim does not support a measured sweep); moved to independent-verifier as a counted Implementations entry
- 2026-11-17 b87: refined with the cascade-blindspot repo note; statement unchanged
