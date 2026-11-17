---
name: A deletion skill's new version moved small eval sets both ways
kind: finding
attached_to:
  - {to: small-gaps-need-intervals, as: evidence+}
---
A deletion skill's newer version scored 38/48 on micro cases against 40/48 before, and 8/9 on mini repos against 6/9: on sets this small, opposite moves of two cases cannot rank the versions.

## Sources
- notes/items/gh-mrzoyo-deslop-gpt.md: docs/0.3.4.md; the one real-repo trial made two small patches, +24/-71 and +14/-8 lines, mostly fallback removals
- sources/repos/MrZoyo__deslop-GPT.md: repo study of docs/0.3.4.md; frozen payloads, inputs, graders and thresholds, 192 calls; the doc says results are mixed

## History
- 2026-11-16 b37: created from deslop
- 2026-11-17 b99: Sources line from the deslop repo study
