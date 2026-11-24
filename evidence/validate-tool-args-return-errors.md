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
- sources/repos/langchain-ai__langgraph.md: tool_node.py returns argument validation errors, minus injected arguments, to the model with 'Please fix your mistakes', and an unknown tool name lists the valid tools; other tool exceptions raise by default
- sources/repos/reticlehq__reticle.md: an upload tool that defaulted every field uploaded an invented placeholder on an unread key and returned ok; it now refuses when nothing it reads was supplied or a key would be dropped (the case to avoid)

## History
- 2026-11-16 b39: created from the pi post
- 2026-11-16 b60: Sources line from Deep Agents; statement unchanged
- 2026-11-18 b137: Sources line from the langgraph repo study
- 2026-11-23 b178: Sources line from the Reticle repo study (removal lens)
