---
name: "A grouped skill index beat a longer flat list, but the smallest collapsed"
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: mixed}
---
For routing to skills, a 13KB index grouped by functional area beat a 25KB flat list on three models (Sonnet 100% vs 86.7%), but a 10KB index of indexes fell to 41.7% on Sonnet.

## Sources
- sources/repos/garrytan__gbrain.md: evals/functional-area-resolver/README.md; 20 same-author fixtures, 3 seeds, lenient scoring; held-out n=5 saturates; one vendor's models; depends on a dispatcher-aware prompt

## History
- 2026-11-23 b177: created from gbrain note item 41 (measurement lens)
