---
name: Search results say what kind of evidence matched
kind: technique
attached_to:
  - {to: tool-output-states-its-limits, as: technique}
---
Return with each search result the kind of evidence that matched and a derived create-safety hint (exists, probable, unknown), so the agent decides whether a page already exists from that, not from a blended score threshold.

## Sources
- sources/repos/garrytan__gbrain.md: src/core/search/evidence.ts; added after an agent read a blended 0.64 as no match and wrote a duplicate page

## History
- 2026-11-17 b126: created from the gbrain repo study
