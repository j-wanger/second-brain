---
name: A blocking hook only writes files; the agent runs the long job visibly
kind: technique
attached_to:
  - {to: enforce-advice-at-action-points, as: technique}
---
Keep a blocking hook fast: it only writes the prompt and a runner script, and its block reason has the agent run the long job as a visible command. One plugin's hook timeout fell from 900 s to 30 s.

## Sources
- notes/items/gh-hamelsmu-claude-review-loop.md: v1.8 (PR #5) moved the cross-model reviewer out of the stop hook
- sources/repos/hamelsmu__claude-review-loop.md: the 30 s stop hook writes the prompt and a runner script; the block reason tells the agent to run it via Bash with a 600000 ms timeout so output streams

## History
- 2026-11-17 b82: created from the claude-review-loop repo study
- 2026-11-17 b130: Sources line from the claude-review-loop repo study
