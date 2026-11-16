---
name: "A few long tool calls held most tool time"
kind: finding
attached_to:
  - {to: judge-part-changes-by-whole-run, as: evidence+}
---
In nine months of two coding agents' traffic, tool calls over 1 minute were 4% of calls but 85% of tool time (4.9% and 92% for one agent, 3.1% and 61% for the other).

## Sources
- notes/items/arxiv-org-abs-2606-30560.md: pools human approval waits and subagent calls; shell time not split by executable, so it does not show tests or builds dominate
- notes/items/arxiv-org-abs-2606-30560.md: within a request tools took 59.8% of response time and generation 41.0%; human idle was 92.3% of session wall time

## History
- 2026-11-16 b42: created from TraceLab
- 2026-11-16 b42: time split per request from the same source added
