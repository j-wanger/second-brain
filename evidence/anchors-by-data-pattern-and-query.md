---
name: Place array-cut anchors by data pattern and query words
kind: technique
attached_to:
  - {to: reduce-bulky-input-before-the-model-reads-it, as: technique}
---
When cutting an array, favour the front for search results, the back for logs and both ends for time series, and shift toward the back or front when the query says latest or first.

## Sources
- sources/repos/headroomlabs-ai__headroom.md: anchor_selector.rs; unmeasured

## History
- 2026-11-17 b130: created from the headroom repo study
- 2026-11-19 b169: moved from keep-loaded-context-small to reduce-bulky-input-before-the-model-reads-it (consolidation): member of the new idea reduce-bulky-input-before-the-model-reads-it
