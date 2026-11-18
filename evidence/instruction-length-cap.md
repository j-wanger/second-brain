---
name: Cap a proposed instruction by prompt, then compression, then truncation
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Cap a proposed instruction's length in three steps: state the cap in the proposal prompt, run one model compression pass, then truncate hard to the word cap (default 1000 words).

## Sources
- notes/items/gh-cmpnd-ai-skilled-proposer.md: proposer.py _enforce_length; hard truncation can cut content, which refuse-over-cap-not-truncate warns against
- sources/repos/cmpnd-ai__skilled-proposer.md: the compression prompt must preserve every strategy, rule and constraint before the hard cut

## History
- 2026-11-16 b27: created from skilled-proposer
- 2026-11-17 b119: Sources line from the skilled-proposer repo study; statement unchanged
