---
name: "Audit agent actions from shell shim, event stream and file snapshots"
kind: technique
attached_to:
  - {to: grade-by-world-evidence, as: technique}
---
Record what an agent did from three channels: a PATH shim logging risky commands, the agent's event stream for internal Read/Edit/Write calls the shell never sees, and SHA-256 snapshots before and after for a file diff.

## Sources
- notes/items/arxiv-org-abs-2605-18583.md: PATH shims alone miss internal tool calls
- notes/items/arxiv-org-abs-2604-04978.md: trace built from the transcript and a shim ops log, with a fallback that rebuilds actions from a before/after state snapshot

## History
- 2026-11-16 b33: created from Overeager Coding Agents
- 2026-11-16 b42: second source added: state-diff fallback catches effects that bypassed the shims
