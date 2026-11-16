---
name: Evolved few-shot contexts carried the gain while task prompts drifted to nonsense
kind: finding
attached_to:
  - {to: ablation-ladder, as: evidence+}
---
In few-shot prompt evolution the evolved contexts dominated and task prompts drifted into nonsense, such as "The mutant", because the score rewarded the context, not the prompt being evolved.

## Sources
- notes/items/arxiv-org-abs-2309-16797.md: Promptbreeder App. J.5; one AddSub run's context held scraped worksheet text

## History
- 2026-11-16 b29: created from Promptbreeder
