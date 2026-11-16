---
name: Open failure bugs with hysteresis and reopen on returning impact
kind: technique
attached_to:
  - {to: exceptions-retire-by-check, as: technique}
---
Activate a failure bug when any impact metric crosses its threshold; deactivate only when every metric is under a lower one. Count only failures no rule already claims, and mark a closure invalid when impact returns.

## Sources
- notes/items/gh-luci-luci-go-blob-main-analysis-readme-md.md: internal/bugs/activation.go, impact over 1, 3 and 7 days; the lower threshold is against weekend noise

## History
- 2026-11-16 b37: created from LUCI Analysis
