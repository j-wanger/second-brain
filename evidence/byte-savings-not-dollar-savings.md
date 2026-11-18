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
- 2026-11-18 b153: Sources line from the rtk repo study; statement unchanged
- 2026-11-18 f-b153: verifier b153 (log 20420): a second study of one repository is not a second source (verifier precedent, f-b144); the authors' savings doc is already cited; rtk-ai__rtk line removed; statement unchanged
