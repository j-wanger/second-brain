---
name: A CI green-rate target with no bound action was never met
kind: finding
attached_to:
  - {to: checks-judged-by-action, as: evidence+}
---
Across 758 daily reliability reports over two years, a project's CI never reached its 80% green pull-request run target; the best day was 67.53%. The reports printed the number, and no rule acted on it.

## Sources
- notes/items/gh-nodejs-reliability.md: the note's own parse of every report, 2024-08-30 to 2026-11-10; the 90% daily target is not measured, since only pull-request runs are walked

## History
- 2026-11-16 b22: created from Node.js reliability reports
