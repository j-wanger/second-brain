---
name: A tool table grown from worker requests raised pass rate over bash only
kind: finding
attached_to:
  - {to: grow-the-harness-from-agent-asks, as: evidence+}
---
On 71 AIOpsLab tasks with one worker, 25 tools built on its requests lifted pass rate from 45/71 to 63/71 against a bash-only agent, at 0.80x time and 0.86x cost; half the table existed after 13 tasks.

## Sources
- notes/items/arxiv-org-abs-2606-15376.md: CoAgent ToolSmith, Sec. 7; the baseline has no prior knowledge, so tools and accumulated domain hints are mixed

## History
- 2026-11-17 b75: created from CoAgent
