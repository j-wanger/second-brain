---
name: The structure of code sets what an agent spends working in it
aliases: [code health and token cost, messy code costs agent tokens]
kind: principle
parent: null
hubs:
  - {hub: wasted-model-calls, role: primary}
relations:
  - {to: passing-code-still-erodes, type: supports, why: "eroded structure that a pass rate hides still costs later agent work"}
  - {to: healthy-code-breaks-less, type: overlaps, why: "shared: the structure of the code an agent works in moves the agent's results; differs: here the tokens a pass spends, there how often an edit breaks the code"}
---
The structure of the code an agent works in sets what a review or fix pass spends there. Which measure carries the cost is open: complex methods did, duplication did not, and file size absorbed a health score's effect.

## Implementations
- notes/items/arxiv-org-abs-2610-21914.md: a pre-registered study of 465 merged agent pull requests regresses review-and-fix tokens on a code-health score of the scored files, per model

## History
- 2026-11-17 f-b64: created (verifier b64, logs 9899, 9902): complexity-smells-predict-fix-cost and file-size-absorbed-health-effect say which code structure sets agent cost, which no idea held; both and code-health-predicted-review-tokens attached
- 2026-11-17 b74: overlaps relation added to healthy-code-breaks-less (new, from the CodeHealth refactoring study); statement unchanged
