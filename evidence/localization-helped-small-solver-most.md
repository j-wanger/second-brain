---
name: Located targets helped a small solver more than a large one
kind: finding
attached_to:
  - {to: give-the-located-target, as: evidence+}
---
Feeding a localization agent's output to a solver raised a 4B solver's SWE-Bench Verified resolution from 13.4% to 17.2%, but a 30B coder's only from 45.2% to 46.0%.

## Sources
- notes/items/arxiv-org-abs-2603-17829.md: downstream experiment in the CodeScout paper

## History
- 2026-11-16 b58: created from CodeScout (arXiv 2603.17829)
