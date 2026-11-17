---
name: Validate tool arguments against a schema and return the errors to the model
kind: technique
attached_to:
  - {to: answers-code-reads-go-through-typed-tools, as: technique}
---
Give each tool a schema, validate the model's arguments against it and return validation errors to the model; split each tool result into text for the model and details for the interface.

## Sources
- notes/items/mariozechner-at-posts-2025-11-30-pi-coding-agent.md: pi's TypeBox schemas checked with AJV
- notes/items/gh-langchain-ai-deepagents.md: the delegation schema rejects invented keys after models put instructions under the wrong key and runs silently succeeded

## History
- 2026-11-16 b39: created from the pi post
- 2026-11-16 b60: Sources line from Deep Agents; statement unchanged
