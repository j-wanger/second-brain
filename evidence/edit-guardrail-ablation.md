---
name: An edit command with a syntax guard beat both no edit command and no guard
kind: finding
attached_to:
  - {to: tool-interface-is-context, as: evidence+}
---
With no edit command an agent resolved 10.3% of tasks, with an edit command but no linter 15.0%, and with edits reverted on new syntax errors 18.0%.

## Sources
- notes/items/arxiv-org-abs-2405-15793.md: Section 5; single runs on 300 tasks
- notes/items/gh-swe-agent-swe-agent.md: the repo study reads the same Table 3 rows; differences of 5 to 23 instances, no significance test

## History
- 2026-11-16 b49: created from SWE-agent
- 2026-11-16 b60: Sources line from the SWE-agent repo study; statement unchanged
