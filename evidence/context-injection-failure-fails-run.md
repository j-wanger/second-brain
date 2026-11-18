---
name: A context step that fails, fails the run
kind: technique
attached_to:
  - {to: guard-fails-closed, as: technique}
---
When the agent's prompt is assembled from shell commands or template variables, any command with a non-zero exit or any unknown variable fails the run, so injected context cannot silently be absent or render blank.

## Sources
- notes/items/gh-mattpocock-sandcastle.md: prompt-file shell expressions run in the sandbox before the agent starts; any non-zero exit fails the run (ADR 0020); unmeasured
- notes/items/gh-openai-symphony.md: Liquid rendered with strict_variables and strict_filters, so an unknown variable fails the run instead of rendering blank; unmeasured
- sources/repos/mattpocock__sandcastle.md: repo study of ADR 0020: retry is safe for idempotent infrastructure, unsafe for prompt content, so prompt expansion fails fast with typed diagnostics

## History
- 2026-11-16 b22: created from Sandcastle (as context-command-failure-fails-run); widened to template variables and renamed in the same batch with Symphony
