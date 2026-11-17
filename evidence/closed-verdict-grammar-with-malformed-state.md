---
name: A closed verdict grammar with malformed as its own state
kind: technique
attached_to:
  - {to: answers-code-reads-go-through-typed-tools, as: technique}
---
Read a reviewer's verdict from a delimited block whose first non-blank line must be one word from a closed set, with each concern in one fixed line pattern; anything else is malformed, its own exit state.

## Sources
- notes/items/gh-nirecom-agents.md: bin/lib/codex-core.sh, malformed exits 3; on a malformed answer the harness hands review to a reviewer of the same family as the builder, losing independence (the case to avoid)
- notes/items/gh-asheshgoplani-agent-deck.md: workers end with one marker line, status in {ok, fail}; any other line is no verdict rather than guessed, and the last valid line wins

## History
- 2026-11-16 b37: created from nirecom agents
- 2026-11-16 b44: Sources line added from agent-deck
