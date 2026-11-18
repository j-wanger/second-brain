---
name: Default subagents start with far more inherited context than lean ones
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: evidence+}
---
Median first-request context: general-purpose subagent 131.1k tokens (852 runs), Explore 60.2k, lean-worker 7.4k (15 runs), lean-checker 7.8k (6 runs); 654 of 852 general-purpose runs never called an MCP tool. Token count only; quality untested.

## Sources
- notes/items/gh-mdalexandre-claude-code-lean-agents.md: measured from one user's transcripts; lean sample 21 runs on one setup; the author says smaller context is not free intelligence
- sources/repos/mdalexandre__claude-code-lean-agents.md: repo study of the README table; one heavy setup on Claude Code 2.1.296; the author says the gap is smaller with a light setup

## History
- 2026-11-17 b74: created from claude-code-lean-agents
