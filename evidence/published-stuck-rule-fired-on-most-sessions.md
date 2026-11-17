---
name: A published stuck rule fired on most sessions of another deployment
kind: finding
attached_to:
  - {to: thresholds-need-provenance, as: evidence+}
---
On 3,197 local coding-agent session logs dominated by six tools, a published 5-in-a-row stuck rule would fire on 2,054 of 3,006 sessions with tool calls, mostly on runs of reads.

## Sources
- notes/items/arxiv-org-abs-2608-23670.md: the note author's read-only measurement; no outcome labels joined, so precision is unknown

## History
- 2026-11-17 b75: created from the agent-trace automata paper
