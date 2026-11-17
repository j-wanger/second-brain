---
name: Give the next evaluation task to an agent picked by Thompson sampling
kind: technique
attached_to:
  - {to: search-from-an-archive, as: technique}
---
Evaluate one task at a time and pick which agent gets the next task by Thompson sampling over its own results, so weak agents stop getting tasks early. This breaks designs that need every arm on the same tasks.

## Sources
- notes/items/arxiv-org-abs-2510-21614.md: HGM hgm.py sample
- notes/items/gh-metauto-ai-hgm.md: HGM repo: evaluation one task at a time, not a fixed batch; each node gets a different random task subset, so counts are unpaired

## History
- 2026-11-16 b62: created, from the Huxley-Godel Machine paper and code
