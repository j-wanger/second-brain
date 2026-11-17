---
name: Call an agent stuck by unmet obligation, not elapsed time
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
Flag an agent as stalled only when work is in flight and its last assistant record is 25+ minutes old, rather than on elapsed time alone.

## Sources
- notes/items/gh-anthropics-claude-code-issues-92264.md: a fleet operator's proposal in issue #92264

## History
- 2026-11-16 b65: created from the Claude Code idle-session park issue
