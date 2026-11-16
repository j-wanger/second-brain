---
name: One agent writes; other agents only inform it
aliases: [single-threaded writes, intelligence not actions, no parallel writers]
kind: pattern
parent: null
hubs:
  - {hub: missing-information, role: primary}
relations:
  - {to: independent-verifier, type: supports, why: "a reviewer that adds findings but never edits is an extra agent contributing intelligence, not actions"}
---
When several agents work on one task, only one of them changes the work. Each action carries unstated choices, so parallel writers conflict; other agents contribute review, answers or gathered results.

## Implementations
- notes/items/cognition-ai-blog-dont-build-multi-agents.md: two subagents splitting a game build made mismatched style choices even with the task copied to each (a toy example, unmeasured)
- notes/items/cognition-ai-blog-dont-build-multi-agents.md: a big model describing edits for a small model to apply was fragile, since small ambiguities produced wrong edits; one model now decides and edits in one action (unmeasured)
- notes/items/cognition-ai-blog-dont-build-multi-agents.md: share full agent traces between agents, not only the task message, so each sees the decisions behind earlier actions (unmeasured)
- bound: notes/items/cognition-ai-blog-dont-build-multi-agents.md: the same vendor's follow-up reports its reviewer works best with a clean context that reads only the diff, against sharing full traces

## History
- 2026-11-16 b9: created from Cognition's multi-agent posts; no idea covered agents splitting one task; closest hub missing-information (each writer acts on a guess at the others' unstated choices); clean-context-reviewer-reports attached to independent-verifier
