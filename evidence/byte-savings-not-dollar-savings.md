---
name: A token-savings headline was a byte ratio on shell output only
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
An output-condensing tool's savings percentage was a byte ratio on shell output only, with tokens estimated as bytes / 4, and the cut dilutes through all input tokens before it reaches cost; its own documentation concedes this.

## Sources
- notes/items/gh-rtk-ai-rtk.md: the authors' own savings doc; no measured cost figure
- sources/repos/rtk-ai__rtk.md: savings-explained.md: 90% fewer output bytes does not make a session 90% cheaper; the ratio holds because one estimator is applied to both sides

## History
- 2026-11-16 b14: created from rtk
- 2026-11-18 b153: Sources line from the rtk repo study; statement unchanged
