---
name: Most benchmark instances gave the same outcome under every compared arm
kind: finding
attached_to:
  - {to: judge-eval-by-signal-to-noise, as: evidence+}
---
On 50 SWE-bench instances run under three tool-surface arms, 44 were unanimous (30 pass, 14 fail), so the arm difference rested on 6 instances.

## Sources
- sources/repos/hyang0129__onlycodes.md: RESULTS_SWE_MINI.md; legacy protocol with readable hidden tests, one run per arm

## History
- 2026-11-17 b131: created from the onlycodes repo study
