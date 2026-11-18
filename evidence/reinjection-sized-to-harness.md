---
name: Size the re-injected workflow block to what the harness already gives
kind: technique
attached_to:
  - {to: persist-state-before-context-loss, as: technique}
---
A session-start hook re-injects workflow context after compaction sized to the harness: a brief reminder of about 50 tokens when a tool server already exposes the commands, a full command reference of about 1-2k tokens otherwise.

## Sources
- sources/repos/gastownhall__beads.md: cmd/bd/prime.go detects whether the MCP server is active; unmeasured

## History
- 2026-11-17 b127: created from the beads repo study; post-compaction-state-reinjection re-injects run state and rules-reinjected-after-compaction-and-spawn the full rule block, neither sizes by harness
