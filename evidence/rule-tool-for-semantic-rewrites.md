---
name: Give the agent a rule tool for rewrites that change behaviour if wrong
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
Give a cleanup agent a deterministic tool for the rewrite step where an error changes behaviour, such as simplifying conditionals after inlining a flag, instead of letting it rewrite by hand.

## Sources
- notes/items/uber-com-us-en-blog-ai-code-cleanup.md: PolyglotPiranha over MCP; its rules propagate along edges until nothing matches, and deletes carry guard filters

## History
- 2026-11-16 b40: created from Uber's AutoClean post
