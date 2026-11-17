---
name: Agents mostly ended their turn while their background command still ran
kind: finding
attached_to:
  - {to: grade-by-world-evidence, as: evidence+}
---
In one user's count, 89% of 64 background commands started by teammate agents had the agent end its turn while the command still ran, so its last message was not a finished report.

## Sources
- notes/items/gh-anthropics-claude-code-issues-100595.md: one commenter's measurement (tjwise99) on issue #100595

## History
- 2026-11-16 b65: created from the Claude Code subagent background-stall issue
