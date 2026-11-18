---
name: A request-rewriting proxy fails open
kind: technique
attached_to:
  - {to: approximate-toward-the-cheap-error, as: technique}
---
A proxy that rewrites model requests to save cost sends the request verbatim on any parse or match failure.

## Sources
- notes/items/arxiv-org-abs-2609-26779.md: proxy.py, engine.py

## History
- 2026-11-17 b81: created from CliffCompaction
- 2026-11-18 b144: Sources line added from the CliffCompaction repo
- 2026-11-18 f-b144: nguyenvuthientrang__cliffcompaction line removed (verifier b144, log 19433): the b81 paper-note line already cites the same fail-open code; a paper and its own repo, or a second study of one repository, is not a second source
