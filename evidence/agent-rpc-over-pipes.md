---
name: Drive the agent over plain pipes, not a terminal
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
Run the agent in its RPC mode on plain pipes, not a PTY, since terminal semantics corrupt JSON. Keep a bounded event journal, write the agent's exit code to a file, and mark busy turns with a file.

## Sources
- notes/items/gh-pi-pod-pipod.md: pipod's per-launch shim agentd.ts; the PTY carries only base64-framed lines; unmeasured

## History
- 2026-11-16 b23: created from pipod
