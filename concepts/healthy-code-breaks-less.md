---
name: Healthier code is broken less by weaker models' edits
aliases: [code health and edit safety, clean code lowers break rate]
kind: principle
parent: null
hubs:
  - {hub: unattributed-results, role: primary}
relations:
  - {to: code-structure-sets-agent-cost, type: overlaps, why: "shared: the structure of the code an agent works in moves the agent's results; differs: that one is the tokens a pass spends, this one how often an edit breaks the code"}
  - {to: scaffolding-expires-with-the-model, type: overlaps, why: "shared: a help that matters for weaker models fades for stronger ones; differs: here the help is the code's structure, not a harness aid"}
---
Code with healthier structure is broken less often when weaker models edit it, but the gap fades as models get stronger, and structure predicts any single edit's outcome poorly. Agent results across code of mixed structure can therefore be confounded.

## Implementations
- notes/items/arxiv-org-abs-2601-02200.md: record a deterministic structure score per target module (complexity, nesting depth, parameter counts) and stratify break or holdout results by it (inferred proposal, untested)

## History
- 2026-11-17 b74: created from the CodeHealth refactoring study; code-structure-sets-agent-cost covers spend only, not breakage, so a partial overlap; clean-code-helped-medium-models-not-agent also attached here
