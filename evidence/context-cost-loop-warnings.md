---
name: Warn the agent at context, cost, file-count and loop thresholds
kind: technique
attached_to:
  - {to: state-budget-standing-each-cycle, as: technique}
---
After each tool call, warn the agent at 35% and 25% context left, at $5, $10 and $50 session cost, past 20 files touched, and when all 5 of the last tool calls are identical.

## Sources
- sources/repos/affaan-m__ECC.md: scripts/hooks/ecc-context-monitor.js; a loop threshold of 3 of 5 fired false warnings on retries and polling

## History
- 2026-11-17 b110: created from the ECC repo study
