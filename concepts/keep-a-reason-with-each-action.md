---
name: Keep the agent's stated reason with each change it makes
aliases: [per-action rationale trail, reason as commit message]
kind: pattern
parent: null
theme: harness-engineering
hubs:
  - {hub: unattributed-results, role: primary}
relations: []
---
Have the agent state a one-sentence reason with every action and store it with the change it makes, such as its commit message, so history shows why each change was made.

## Implementations
- sources/repos/dagger__container-use.md: every tool takes a required explanation argument that becomes the commit message (mcpserver/args.go, repository/git.go; unmeasured)
- sources/repos/langchain-ai__open-swe.md: selected tools take a required display_description placed first in the schema, so the model writes a label before the arguments; the transcript keeps it and the tool runs without it (unmeasured)
- sources/repos/yamadashy__repomix.md: a contextual-commit skill writes the session's intent, alternatives, constraints and learnings as typed lines in the commit body so the why survives the session (unmeasured)

## History
- 2026-11-17 f-b121: created from the container-use repo study (verifier b121, log 16876: no idea covered a per-action rationale trail, so the outcome is new, not a technique of tool-interface-is-context; derived-knowledge-checkable-against-origin checked: it is about derived views, not recorded reasons); the technique explanation-arg-becomes-commit-message is folded in
- 2026-11-18 b137: refined with the open-swe repo study; statement unchanged
- 2026-11-18 b164: refined with the Repomix repo study; statement unchanged
