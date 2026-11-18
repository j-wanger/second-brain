---
name: Try structured output first, then a forced tool, and remember which worked
kind: technique
attached_to:
  - {to: answers-code-reads-go-through-typed-tools, as: technique}
---
Send a judge's verdict by structured output first and fall back to a forced tool call only if the provider refuses; remember the working transport per backend, model and route. Forcing a tool also skips thinking, per vendor docs.

## Sources
- sources/repos/fullsend-ai__agent-eval-harness.md: score.py and specs/015-judge-verdict-transport/spec.md

## History
- 2026-11-17 b126: created from the agent-eval-harness repo study
