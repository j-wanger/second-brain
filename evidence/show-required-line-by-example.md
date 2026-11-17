---
name: Show the exact required output line in a few examples
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
Where code parses a model's text output, show the exact required line in one to three concrete examples rather than only describing it, and keep a strict parser that rejects and asks again.

## Sources
- notes/items/anthropic-com-engineering-advanced-tool-use.md: the note's transfer of the input-examples result; inferred; examples only lower the reject rate

## History
- 2026-11-16 b61: created from Anthropic's advanced tool use post
- 2026-11-16 f-b61: moved from answers-code-reads-go-through-typed-tools to deterministic-baseline-first, beside reprompt-until-format-then-parse (verifier b61, log 9490): parsing free-text output is the alternative the typed-tools idea rejects; still inferred
