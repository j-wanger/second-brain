---
name: Compact once at a threshold, not continuously
kind: technique
attached_to:
  - {to: stable-prefix-for-cache, as: technique}
---
Let the context grow untouched until a token threshold, then compact once, so the prefix cache stays valid between compactions and the token curve looks like a cliff.

## Sources
- notes/items/arxiv-org-abs-2609-26779.md: section 2.1
- sources/repos/Ark0N__Codeman.md: src/session-auto-ops.ts compacts at 110_000 tokens and clears at 140_000, sent only when the agent is idle and never both at once (unmeasured)

## History
- 2026-11-17 b81: created from CliffCompaction
- 2026-11-17 b88: Sources line from the Codeman repo; statement unchanged
