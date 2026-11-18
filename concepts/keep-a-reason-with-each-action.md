---
name: Keep the agent's stated reason with each change it makes
aliases: [per-action rationale trail, reason as commit message]
kind: pattern
parent: null
hubs:
  - {hub: unattributed-results, role: primary}
relations: []
---
Have the agent state a one-sentence reason with every action and store it with the change it makes, such as its commit message, so history shows why each change was made.

## Implementations
- sources/repos/dagger__container-use.md: every tool takes a required explanation argument that becomes the commit message (mcpserver/args.go, repository/git.go; unmeasured)

## History
- 2026-11-17 f-b121: created from the container-use repo study (verifier b121, log 16876: no idea covered a per-action rationale trail, so the outcome is new, not a technique of tool-interface-is-context; derived-knowledge-checkable-against-origin checked: it is about derived views, not recorded reasons); the technique explanation-arg-becomes-commit-message is folded in
