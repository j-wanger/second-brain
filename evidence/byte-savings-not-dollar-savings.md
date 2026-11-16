---
name: A token-savings headline was a byte ratio on shell output only
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
An output-condensing tool's savings percentage was a byte ratio on shell output only, with tokens estimated as bytes / 4, and the cut dilutes through all input tokens before it reaches cost; its own documentation concedes this.

## Sources
- notes/items/gh-rtk-ai-rtk.md: the authors' own savings doc; no measured cost figure

## History
- 2026-11-16 b14: created from rtk
