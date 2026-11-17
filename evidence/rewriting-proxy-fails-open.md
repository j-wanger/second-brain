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
