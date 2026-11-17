---
name: End compressed output with a marker that names the cut and fetches it
kind: technique
attached_to:
  - {to: tool-output-states-its-limits, as: technique}
  - {to: raw-value-summary-key, as: technique}
---
When output shrinks below half, store the original under a hash and end the output with a marker naming what was dropped and how to retrieve it, so the agent can judge relevance before fetching.

## Sources
- notes/items/gh-headroomlabs-ai-headroom.md: CCR marker and headroom_retrieve tool; unmeasured

## History
- 2026-11-16 b60: created from the Headroom repo study
