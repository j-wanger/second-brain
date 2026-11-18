---
name: Adding relationship retrieval raised recall on relationship questions
kind: finding
attached_to:
  - {to: hybrid-retrieval, as: evidence+}
---
On 145 relationship questions over a 240-page generated corpus, turning on relationship retrieval with everything else fixed raised mean R@5 from 0.6626 to 0.7241, better on 45 of 435 question runs and worse on none.

## Sources
- sources/repos/garrytan__gbrain.md: docs/architecture/RETRIEVAL.md; three ingestion orders; an older, larger headline is marked superseded; does not predict another corpus

## History
- 2026-11-17 b126: created from the gbrain repo study
