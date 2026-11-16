---
name: Organize memory in a forked review agent with a narrow tool set
kind: technique
attached_to:
  - {to: capture-now-organize-later, as: technique}
---
Replay the session in a background fork reusing the parent's prompt cache, advertises the parent's tools for cache parity but may call only memory, skill and read-only tools; a cheaper-model fork gets the last 24 messages verbatim, older ones summarized.

## Sources
- notes/items/gh-nousresearch-hermes-agent.md: Hermes Agent background review, tool whitelist enforced at dispatch (unmeasured)

## History
- 2026-11-16 b31: created from Hermes Agent
