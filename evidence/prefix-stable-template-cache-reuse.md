---
name: A prefix-stable chat template raised prompt-cache reuse to nearly all
kind: finding
attached_to:
  - {to: stable-prefix-for-cache, as: evidence+}
---
A chat template that moved tool definitions to the last user message broke prefix caching; keeping tools in the system block raised cached tokens on the next request from 44.22% to 99.82% and cut re-evaluated tokens from 4752 to 15.

## Sources
- sources/repos/HKUDS__nanobot.md: configure-ollama-prompt-cache.md; one controlled test, one local model and slot, called a diagnostic example, not a guarantee

## History
- 2026-11-17 b94: created from the nanobot repo note
