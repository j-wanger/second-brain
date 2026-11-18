---
name: On an input-too-long error, halve the questions, then the shared state
kind: technique
attached_to:
  - {to: retry-only-on-the-cause, as: technique}
---
On an input-too-long error, split the question set in half recursively; with one question left, drop previous messages, then halve the current message from the front; raise if it still does not fit.

## Sources
- sources/repos/getzep__graphiti.md: graphiti_core/llm_client/jev_client.py and decision_prompts.py; unmeasured

## History
- 2026-11-17 b127: created from the Graphiti repo study; retry-without-diff-when-prompt-too-long drops one prompt part instead
