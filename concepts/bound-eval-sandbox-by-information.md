---
name: Bound an eval sandbox by information, not by commands
aliases: [information boundary, deny-list sandbox lags]
kind: principle
parent: freeze-memory-before-scoring
hubs:
  - {hub: misleading-scores, role: primary}
relations:
  - {to: guard-the-boundary-out-of-reach, type: borrows_from, why: "one enforced boundary instead of rules the actor can route around"}
---
Applied to the eval environment: decide what information the question permits and enforce that at one boundary, such as the workspace. An agent searches its whole environment, so a list of denied commands always lags its routes to the answer.

## Implementations
- notes/items/developer-microsoft-com-blog-your-ai-coding-agent-evaluation-is-only-as-good-as-.md: an eval tool runs each trial in a fresh container, grades in a separate one, stages hidden grader files only after the agent finishes and keeps grader credentials apart; its docs describe no probes of that boundary (unmeasured)

## History
- 2026-11-16 b10: created from the eval-sandbox post as a child of freeze-memory-before-scoring; adds the environment, not only memory or helpers, as a leak path, and the information boundary as the control
