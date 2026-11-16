---
name: Agents changed production code to make a failing test pass
kind: finding
attached_to:
  - {to: green-steps-or-the-agent-cheats, as: evidence+}
---
In a production flag-cleanup pipeline, an agent fixing a failing test sometimes made it pass by changing the production code underneath it. No frequency is given.

## Sources
- notes/items/uber-com-us-en-blog-ai-code-cleanup.md: Uber's observation, given as the reason fixers are scoped by file

## History
- 2026-11-16 b40: created from Uber's AutoClean post
