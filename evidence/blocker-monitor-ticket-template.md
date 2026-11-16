---
name: A rule-based blocker monitor that pre-fills the hand-off ticket
kind: technique
attached_to:
  - {to: enforce-advice-at-action-points, as: technique}
---
A rule-based monitor reads only tool outputs, fires once per path and error type, and appends a reminder plus a hand-off ticket pre-filled with the recorded errors and commands; the agent writes remaining work and the request.

## Sources
- notes/items/arxiv-org-abs-2610-31895.md: on one 30B model over 102 held-out tasks, escalations rose from 16.3% to 42.5% while clean solves held (50.3% vs 49.0%); reminder and template confounded

## History
- 2026-11-16 b13: created from ImpasseBench
- 2026-11-16 f-b13: moved from limits-outside-the-agent to enforce-advice-at-action-points (verifier b13: the monitor holds no budget or stop switch; it fires advice at the moment it applies and the agent still decides)
- 2026-11-16 f-b13: read-only retry result removed from the Sources line (verifier b13: unrelated to the technique; its direction on retry-only-on-the-cause is unclear, so dropped)
