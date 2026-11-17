---
name: Review commented on few secrets leaked in agent pull requests
kind: finding
attached_to:
  - {to: guard-the-boundary-out-of-reach, as: evidence+}
---
Of 74 genuine secrets in agent pull requests, a bot or human review comment flagged 14; on a public repository the push itself is the leak, so later review only reports it.

## Sources
- notes/items/arxiv-org-abs-2607-12428.md: Sec. 3.2; the note's placement reading

## History
- 2026-11-16 b65: created from the agent pull-request security-debt paper
