---
name: "Four in ten lines of agent code never reached the commit"
kind: finding
attached_to:
  - {to: grade-by-world-evidence, as: evidence+}
---
In 17,819 real coding-agent sessions linked to commits, 59.4% of agent-written code survived to the commit; most of the loss was lines the human deleted (29.8%). 41% of sessions were vibe coding, the agent writing 99% or more.

## Sources
- notes/items/arxiv-org-abs-2604-20779.md: observational; self-selected open-source early adopters, about 69% one agent and about 16% from one vendor's repo

## History
- 2026-11-16 b42: created from SWE-chat
