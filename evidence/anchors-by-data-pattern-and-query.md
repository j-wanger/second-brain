---
name: Place array-cut anchors by data pattern and query words
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
When cutting an array, favour the front for search results, the back for logs and both ends for time series, and shift toward the back or front when the query says latest or first.

## Sources
- sources/repos/headroomlabs-ai__headroom.md: anchor_selector.rs; unmeasured

## History
- 2026-11-17 b130: created from the headroom repo study
