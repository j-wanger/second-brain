---
name: Order the prompt from most stable to least for caching
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Put fixed instructions first, then slow-changing material, then random samples, then new feedback last, so successive calls share the longest prefix the provider can cache.

## Sources
- notes/items/arxiv-org-abs-2610-03675.md: sec. 2.2; pricing.py bills cache-read tokens separately; no measured saving reported
- notes/items/gh-openclaw-openclaw.md: stable workspace files above a prompt-cache boundary, tool catalogs and per-turn facts below, so the cached prefix stays byte-identical

## History
- 2026-11-16 b18: created from FrugalEvo
- 2026-11-16 b31: Sources line from OpenClaw; statement unchanged
