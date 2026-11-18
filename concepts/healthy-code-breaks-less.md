---
name: Healthier code was broken less by medium models' refactoring
aliases: [code health and edit safety, clean code lowers break rate]
kind: principle
parent: null
hubs:
  - {hub: unattributed-results, role: primary}
relations:
  - {to: passing-code-still-erodes, type: overlaps, why: "shared: the structure of the code an agent works in moves the agent's results; differs: that one is the tokens a pass spends, this one how often an edit breaks the code"}
  - {to: scaffolding-expires-with-the-model, type: overlaps, why: "shared: a help that mattered for medium models showed no significant gap for the strongest; differs: here the help is the code's structure, not a harness aid"}
status: dropped
demoted_to: healthy-code-breaks-less
---
Refactoring edits by medium-size models broke healthier single-file code less often; the two strongest systems tested showed no significant gap, and code health predicted single outcomes poorly.

## Implementations
- notes/items/arxiv-org-abs-2601-02200.md: record a deterministic structure score per target module (complexity, nesting depth, parameter counts) and stratify break or holdout results by it (inferred proposal, untested)

## History
- 2026-11-17 b74: created from the CodeHealth refactoring study; code-structure-sets-agent-cost covers spend only, not breakage, so a partial overlap; clean-code-helped-medium-models-not-agent also attached here
- 2026-11-17 f-b74: verifier b74 (log 11388): statement limited to what was measured (refactoring, medium models, single-file code; no significant gap for the strongest two), the note's inferred confound sentence dropped, placed under wasted-model-calls beside code-structure-sets-agent-cost
- 2026-11-17 f-fix-b75: primary hub moved back from wasted-model-calls to unattributed-results (verifier fix-b75, log 12074); no hub sentence covers code structure changing how often edits break code (store_gap); statement unchanged
- 2026-11-18 c: demoted to finding healthy-code-breaks-less on passing-code-still-erodes: "Refactoring edits by medium-size models broke healthier single-file code less often" is a measured result, not a rule; it supports passing-code-still-erodes's point that code structure matters beside the pass rate ("Track structure with a deterministic measure").
