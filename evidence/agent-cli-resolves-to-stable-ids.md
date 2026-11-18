---
name: Agent CLI resolves human input to stable IDs
kind: technique
attached_to:
  - {to: tool-interface-is-context, as: technique}
---
Build a CLI for an agent from small composable commands (discover, resolve, read), resolve what a person typed to a stable ID so the agent stops re-searching, emit JSON on stdout, diagnostics on stderr, and start shallow.

## Sources
- sources/repos/openai__skills.md: cli-creator skill and its agent-cli-patterns reference (unmeasured)

## History
- 2026-11-18 b147: created from the OpenAI skills catalog repo study
