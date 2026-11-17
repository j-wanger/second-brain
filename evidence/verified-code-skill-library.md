---
name: Store verified task code as retrievable skills
kind: technique
attached_to:
  - {to: induce-routines-from-successes, as: technique}
---
Save the code of each task that passes verification, have a model write a description of it, embed the description, and paste the full code of the top-k most similar skills (default 5) into later prompts.

## Sources
- notes/items/arxiv-org-abs-2305-16291.md: section 2.2, voyager/agents/skill.py
- sources/repos/MineDojo__Voyager.md: repo study; a program is added only when info success is true, its description embedded, retrieval top-k 5 by default

## History
- 2026-11-16 b49: created from Voyager
- 2026-11-17 b99: Sources line from the Voyager repo study
