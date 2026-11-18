---
name: Warn on projected spend in a usage window, not current spend
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
Group usage into the provider's 5-hour windows, starting at the hour floor of the first entry; extrapolate the active window's burn rate to its end and warn once the projection passes 0.8 of the limit.

## Sources
- sources/repos/ccusage__ccusage.md: blocks.rs and docs/guide/blocks-reports.md (unmeasured)

## History
- 2026-11-17 b118: created from the ccusage repo
