---
name: Per-line static quality barely moved on resolved agent patches
kind: finding
attached_to:
  - {to: passing-code-still-erodes, as: evidence-}
---
Static analysis of resolved agent patches found tiny quality changes: complexity per line moved from 0.2632 to 0.2637 for one agent, zero vulnerabilities pre or post, bug deltas never significant. Per-line ratios over whole touched files dilute small patches.

## Sources
- notes/items/arxiv-org-abs-2410-12468.md: SonarQube on pre and post files, single patches, not iterations; significance and effect-size columns disagree

## History
- 2026-11-17 b74: created from the SWE-bench Verified patch audit
