---
name: A helper added to satisfy the judge was reverted because the agent rarely called it
kind: finding
attached_to:
  - {to: regularize-search-moves, as: evidence+}
---
A citation helper, proposed because the judge penalized missing evidence, was reverted because the agent rarely called it: it passed on theory and failed on use.

## Sources
- notes/items/arxiv-org-abs-2611-03434.md: Section 2.2 example; memory tools and a non-answer retry loop stayed

## History
- 2026-11-16 b34: created from CLEO
- 2026-11-16 f-b34: moved from small-always-loaded-layer (evidence-) to regularize-search-moves (evidence+) (verifier b34, log 4514): a helper tool added to satisfy the judge, then reverted for no use, is no added cost without gain, not context moved out of the always-loaded layer
