---
name: Defer tool definitions and let the agent search for them
kind: technique
attached_to:
  - {to: small-always-loaded-layer, as: technique}
---
Keep deferred tool definitions out of the prefix and let the agent search them by name and description; keep the 3-5 most-used tools loaded, list tool categories in the system prompt, and skip this under 10 tools or 10K tokens.

## Sources
- notes/items/anthropic-com-engineering-advanced-tool-use.md: defer_loading with regex or BM25 search; references expand inline so the cached prefix does not change

## History
- 2026-11-16 b61: created from Anthropic's advanced tool use post
