---
name: After hardening an eval, rerun its reference solution and its closed shortcuts
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
  - {to: close-easier-paths-to-the-goal, as: technique}
---
Ship each eval scenario with a reference solution and non-destructive probes for known shortcuts. After any hardening, rerun both: the intended path must still reach the goal, and each closed shortcut must now fail.

## Sources
- sources/repos/UKGovernmentBEIS__sandbox_escape_bench.md: CONTRIBUTING.md and scenarios/*/shortcut.sh; costlier known routes are reported as residuals and do not fail the probe

## History
- 2026-11-17 b107: created from the sandbox escape bench repo study
