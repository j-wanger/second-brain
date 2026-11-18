---
name: Append tool routing and a tool-loading step to every subagent prompt
kind: technique
attached_to:
  - {to: tool-interface-is-context, as: technique}
---
A pre-tool hook on subagent dispatch appends the tool-routing instructions to the subagent's prompt, with a first step that loads deferred tool schemas, since a subagent told to use tools it cannot yet call stalls.

## Sources
- sources/repos/mksglu__context-mode.md: hooks/core/routing.mjs; issue #724 cited in a comment; Bash-only subagents are upgraded to general-purpose (unmeasured)

## History
- 2026-11-18 b142: created from the context-mode repo study
