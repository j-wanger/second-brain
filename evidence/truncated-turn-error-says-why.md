---
merged_into: truncation-specific-retry-message
name: Tell the model its turn was cut at the output limit
kind: technique
attached_to:
  - {to: tool-interface-is-context, as: technique}
---
When a reply hits the output token limit before any tool call, the error says so and asks for a more concise reply ending in exactly one tool call, instead of a generic format error.

## Sources
- sources/repos/THU-Agent__continual-harness-evolution.md: the seed agent's mini.yaml format-error template, keyed on finish_reason; unmeasured

## History
- 2026-11-17 b106: created from the continual-harness-evolution repo
- 2026-11-17 m-b103: merged into truncation-specific-retry-message (b104, mini-swe-agent, older): the same finish_reason-keyed message telling a cut-off model to reply concisely instead of a generic format error
