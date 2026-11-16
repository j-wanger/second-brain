---
name: Group failures by normalized first line, counted per change
kind: technique
attached_to:
  - {to: error-analysis-before-evaluators, as: technique}
---
Group failed runs by a normalized first line of the failure, count distinct changes rather than runs so one change's several sub-builds count once, and skip runs with more than 10 failed sub-builds as probable real breaks.

## Sources
- notes/items/gh-nodejs-reliability.md: node-core-utils failure_aggregator.js and skipMoreThan; printing only groups that hit two or more changes hid one-off failures (issue 1699)

## History
- 2026-11-16 b22: created from Node.js reliability reports
