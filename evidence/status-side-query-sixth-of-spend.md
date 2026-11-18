---
name: A harness status side query took about a sixth of spend
kind: finding
attached_to:
  - {to: record-harness-version, as: evidence+}
---
A coding-agent harness summarized each background agent's transcript every 30 seconds for a status line. It took 16.4 % of spend and 19.7 % of requests, about 9,000 input tokens per output token; four other users reported 18-26 %.

## Sources
- notes/items/gist-github-com-flamerix-ai-c3905705cc4205e5de3011fa2e74efce.md: the authors' telemetry plus user reports in an open issue; not independently verified
- sources/repos/gist__flamerix.md: the same gist read as a repo study (README table, one week before vs 2 days after the hook)

## History
- 2026-11-17 b78: created from the agent_summary gist
- 2026-11-17 b128: Sources line from the repo study of the same gist
