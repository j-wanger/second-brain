---
name: A crashing pre-tool hook silently disabled all interception
kind: finding
attached_to:
  - {to: guard-fails-closed, as: evidence+}
---
On a real eval run, a pre-tool hook that crashed was treated by the agent CLI as pass-through, which silently disabled all interception.

## Sources
- sources/repos/fullsend-ai__agent-eval-harness.md: skills/eval-run/scripts/tools.py comment; one observed run

## History
- 2026-11-17 f-b126: created (verifier b126, log 17429): the observed fail-open result, moved out of the hook-answers-agent-questions-in-eval statement into its own finding
