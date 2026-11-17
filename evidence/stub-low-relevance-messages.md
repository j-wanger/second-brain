---
name: Stub low-relevance messages behind a retrieve tool, outside the cache prefix
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
  - {to: stable-prefix-for-cache, as: technique}
---
Above a 200_000-token trigger, score messages for relevance to the last user message and replace low scorers with stubs naming a retrieval key. Never touch system messages, the last turns, or anything inside the provider's cache prefix.

## Sources
- sources/repos/BerriAI__litellm.md: compression/compress.py and message_stubbing.py; tool-use spans kept or dropped whole; docstring and code disagree on the target

## History
- 2026-11-17 b89: created from the litellm repo note
