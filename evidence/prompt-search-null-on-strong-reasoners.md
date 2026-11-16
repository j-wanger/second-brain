---
name: Structured prompt search gave no significant gain on strong reasoners
kind: finding
attached_to:
  - {to: ablation-ladder, as: evidence+}
---
Compared paired and same day against the base prompt, structured prompt search gave no significant accuracy gain on strong reasoning models.

## Sources
- notes/items/arxiv-org-abs-2611-01135.md: main result; splits are tiny (5 dev, 8 validation, 20 holdout), single-call exact-match tasks
- notes/items/gh-twaldin-hone.md: hone's v1 writeup: on gpt-5.4 the seed prompt was already saturated and nothing improved; one run, no test

## History
- 2026-11-16 b19: created from the prompt-search null-result paper
- 2026-11-16 b24: gained a Sources line from hone
