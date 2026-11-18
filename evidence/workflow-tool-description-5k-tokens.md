---
name: A workflow tool's description added about 5k tokens to every turn
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: evidence+}
---
Enabling one workflow tool added about 5k tokens (about 22 KB) of description to every turn's system prompt, used or not; a full agent tool description ran about 1,400 tokens and its compact mode about 75% smaller.

## Sources
- sources/repos/tintinweb__pi-subagents.md: CHANGELOG.md and README.md; approximate sizes, the 1,400 with default agents; no method or tokenizer stated

## History
- 2026-11-18 b160: created from the pi-subagents repo study
