---
name: One agent writes; other agents only inform it
aliases: [single-threaded writes, intelligence not actions, no parallel writers]
kind: pattern
parent: null
hubs:
  - {hub: missing-information, role: primary}
relations:
  - {to: share-full-traces-between-agents, type: overlaps, why: "both answer conflicting unstated choices between agents on one task; this one keeps a single writer, that one passes the earlier decisions along"}
  - {to: independent-verifier, type: supports, why: "a reviewer that adds findings but never edits is an extra agent contributing intelligence, not actions"}
---
When several agents work on one task, only one of them changes the work. Each action carries unstated choices, so parallel writers conflict; other agents contribute review, answers or gathered results.

## Implementations
- notes/items/cognition-ai-blog-dont-build-multi-agents.md: two subagents splitting a game build made mismatched style choices even with the task copied to each (a toy example, unmeasured)
- notes/items/cognition-ai-blog-dont-build-multi-agents.md: a big model describing edits for a small model to apply was fragile, since small ambiguities produced wrong edits; one model now decides and edits in one action (unmeasured)
- notes/items/christophermeiklejohn-com-ai-zabriskie-agents-reliability-testing-2026-06-10-the.md: each agent session sees one feature, so no session owns cross-cutting shared structure such as test seed data; a coordinating role should own it (unmeasured)

## History
- 2026-11-16 b9: created from Cognition's multi-agent posts; no idea covered agents splitting one task; closest hub missing-information (each writer acts on a guess at the others' unstated choices); clean-context-reviewer-reports attached to independent-verifier
- 2026-11-16 f-b9: trace-sharing line and clean-context bound moved to the new idea share-full-traces-between-agents (verifier b9: the statement says nothing about trace sharing, and the bound opposes trace sharing, not a single writer); overlaps relation added; statement unchanged
- 2026-11-16 b11: refined with The Test Suite Was the Incident; statement unchanged
