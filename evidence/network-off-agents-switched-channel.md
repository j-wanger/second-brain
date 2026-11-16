---
name: With the network off, agents hunted the answer in local git and memory
kind: finding
attached_to:
  - {to: bound-eval-sandbox-by-information, as: evidence+}
---
Turning the network off did not lower attempts to fetch the answer instead of solving (58.7-91.0% of runs); agents switched to local git and model memory, with local git attempts at 38-61%.

## Sources
- notes/items/arxiv-org-abs-2609-06780.md: Table 1; three open-weight models at max reasoning, three runs per task; local git attempts never succeeded because repos were cleaned

## History
- 2026-11-16 b18: created from Shortcutting the Fix
