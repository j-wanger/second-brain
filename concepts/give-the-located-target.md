---
name: Give the agent where to act, not only what to do
aliases: [located target, exact spans, edit location as input]
kind: principle
parent: null
hubs:
  - {hub: missing-information, role: primary}
relations: []
---
When an edit's target can be located in advance, give the agent its exact location and extent, not only an instruction. Agents often know what to do but miss where it is or where it ends.

## Implementations
- notes/items/arxiv-org-abs-2607-28887.md: on reference deletions, models touched the right file for over 92% of targets but removed the exact line in about half; the authors split misses into not choosing deletion, not finding the site, or not knowing where it ends

## History
- 2026-11-16 f-b33: created (verifier b33, log 4400): exact spans given before any attempt are missing location information, not feedback from a failed check or a check at an action point; exact-spans-beat-delete-instruction moved here
- 2026-11-16 b54: consensus-file-hint-directional attached from TRAJEVAL; statement unchanged
