---
name: The structure of code predicted what an agent spent working in it
aliases: [code health and token cost, messy code costs agent tokens]
kind: principle
parent: null
hubs:
  - {hub: wasted-model-calls, role: primary}
relations:
  - {to: passing-code-still-erodes, type: supports, why: "eroded structure that a pass rate hides still costs later agent work"}
  - {to: passing-code-still-erodes, type: overlaps, why: "shared: the structure of the code an agent works in moves the agent's results; differs: here the tokens a pass spends, there how often an edit breaks the code"}
status: dropped
demoted_to: code-structure-sets-agent-cost
---
In one observational study, the structure of the code an agent works in predicted what a review-and-fix pass spent there. Which measure carries it is open: complex methods did, duplication did not, and file size absorbed a health score's effect.

## Implementations
- notes/items/arxiv-org-abs-2610-21914.md: a pre-registered study of 465 merged agent pull requests regresses review-and-fix tokens on a code-health score of the scored files, per model

## History
- 2026-11-17 f-b64: created (verifier b64, logs 9899, 9902): complexity-smells-predict-fix-cost and file-size-absorbed-health-effect say which code structure sets agent cost, which no idea held; both and code-health-predicted-review-tokens attached
- 2026-11-17 b74: overlaps relation added to healthy-code-breaks-less (new, from the CodeHealth refactoring study); statement unchanged
- 2026-11-17 f-fix-b67: statement and name hedged (verifier fix-b67, log 10936): 'sets' asserted a causal claim from one observational study whose main measure stopped mattering once file size was controlled; file-size-absorbed-health-effect now attached as evidence-
- 2026-11-17 f-b100: file-split-cuts-naive-reads-only also attached as evidence- (verifier b100, log 14468); statement unchanged
- 2026-11-18 c: demoted to finding code-structure-sets-agent-cost on passing-code-still-erodes: "In one observational study, the structure of the code ... predicted what a review-and-fix pass spent" is a measured result; it supports passing-code-still-erodes's "track structure with a deterministic measure beside the pass rate".
