---
name: Keep only the latest lessons in working memory
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
aliases: [sliding-window memory]
---
Across retries of one task, carry a small window of the latest diagnoses as content, not a growing log. The most recent lesson is the useful one.

## Sources
- notes/items/arxiv-org-abs-2303-11366.md: Reflexion caps reflections at 1 to 3; each retry in code sees only the latest one
- sources/repos/noahshinn__reflexion.md: alfworld_trial.py and generate_reflections.py pass only the 3 most recent reflections; runs use 10 trials

## History
- 2026-11-15 b1: created from Reflexion, partial overlap with small-always-loaded-layer
- 2026-11-15 s1: placed under new parent keep-loaded-context-small; overlap with small-always-loaded-layer dropped (shared part is the parent); statement cut to what it adds
- 2026-11-16 s2: moved from concepts/ to evidence/ as a technique attached to keep-loaded-context-small (hub review v2, signed off); hub links and concept relations dropped
- 2026-11-18 b144: Sources line from the Reflexion repo
