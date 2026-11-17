---
name: Loading every chunk description up front collapsed accuracy
kind: finding
attached_to:
  - {to: small-always-loaded-layer, as: evidence+}
  - {to: keep-loaded-context-small, as: evidence+}
---
Hierarchical routing with every chunk description always loaded never won; on one harness it collapsed En.MC to 0.640 and En.QA to 0.512, and with a 20-book library it tracked raw files down while the flat pack held 0.462 against 0.257.

## Sources
- notes/items/arxiv-org-abs-2607-17598.md: Tables 1-3; the authors attribute the library drop to always-loaded descriptions filling context; corpus size sampled at three points

## History
- 2026-11-16 b63: created from the progressive-disclosure paper
