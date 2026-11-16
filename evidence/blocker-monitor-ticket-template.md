---
name: A rule-based blocker monitor that pre-fills the hand-off ticket
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
A rule-based monitor reads only tool outputs, fires once per path and error type, and appends a reminder plus a hand-off ticket pre-filled with the recorded errors and commands; the agent writes remaining work and the request.

## Sources
- notes/items/arxiv-org-abs-2610-31895.md: on one 30B model over 102 held-out tasks, escalations rose from 16.3% to 42.5% while clean solves held (50.3% vs 49.0%); reminder and template confounded; limited retries of read-only queries (three attempts, waits of 1 s and 2 s) did not change task success

## History
- 2026-11-16 b13: created from ImpasseBench
