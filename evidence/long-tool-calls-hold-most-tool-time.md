---
name: "A few long tool calls held most tool time"
kind: finding
attached_to:
  - {to: judge-part-changes-by-whole-run, as: evidence+}
---
In nine months of two coding agents' traffic, tool calls over 1 minute were 4% of calls but 85% of tool time (4.9% and 92% for one agent, 3.1% and 61% for the other).

## Sources
- notes/items/arxiv-org-abs-2606-30560.md: pools human approval waits and subagent calls; shell time not split by executable, so it does not show tests or builds dominate
- notes/items/gh-uw-syfi-tracelab.md: the repository study restates the figure: for one agent, calls over one minute are 4.9% of calls but 92% of tool time, from one lab's daily use

## History
- 2026-11-16 b42: created from TraceLab
- 2026-11-16 b42: time split per request from the same source added
- 2026-11-16 f-b42: second Sources line removed (verifier b42, log 5906): the response and session time split does not support the long-call statement
- 2026-11-16 f-b47: Sources line from TraceLab (verifier b47, log 7030: logged but never written)
