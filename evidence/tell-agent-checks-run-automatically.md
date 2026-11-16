---
name: Tell the agent which checks run without it
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
When the harness runs lint and tests itself after each edit, say so in the agent's prompt, so it does not run or suggest them.

## Sources
- notes/items/aider-chat-docs-usage-lint-test-html.md: aider's system prompt says the user's pre-commit runs these lint commands, "don't suggest running them"

## History
- 2026-11-16 b12: created from aider's lint and test loop
