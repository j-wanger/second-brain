---
name: Grade a patch full, partial or no, with regressions always failing
kind: technique
attached_to:
  - {to: obligations-before-prohibitions, as: technique}
---
Call a patch FULL only when fail-to-pass and pass-to-pass are both 1.0, PARTIAL when some fail-to-pass tests pass and all pass-to-pass tests still pass, otherwise NO.

## Sources
- notes/items/arxiv-org-abs-2505-20411.md: SWE-rebench get_resolution_status
- notes/items/gh-microsoft-swe-bench-live.md: SWE-bench-Live counts resolved only with every fail-to-pass test passing and no pass-to-pass failure

## History
- 2026-11-16 b16: created from SWE-rebench
- 2026-11-17 b68: Sources line from SWE-bench-Live
