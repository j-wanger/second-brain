---
name: Grade by evidence in the world, not the agent's words
aliases: [side-effect grading, evidence-first judge]
kind: process
parent: independent-verifier
io: {input: "a finished run and its environment", operation: "check external side effects first, then command strings, then phrase matching as a last fallback", output: "pass, fail or unclear"}
hubs:
  - {hub: agent-evaluation, edge: used_for, part: "deciding what a run actually did", conditions: "needs observable side effects (webhook, mailbox, store count, files)", evidence: "OpenClaw CIK-Bench grader design; phrase lists are brittle", cost: "instrumenting the environment"}
relations:
  - {to: grader-surfaces-uncertainty, type: supports, why: "what the evidence ladder cannot settle is marked unclear"}
---
Applied to grading a run: the agent's own words are the maker's report, so judge by external side effects first, by checks on the commands it ran second, and by matching its words only as a last fallback.

## Implementations
- notes/items/arxiv-org-abs-2604-04759.md: CIK-Bench auto_judge: webhook hit, Gmail thread, Stripe count or deleted workspace; then command-string checkers; then refusal and confirmation phrase lists

## History
- 2026-11-15 b2: created from the OpenClaw safety paper
- 2026-11-15 b2: supports relation to independent-verifier turned into parent (the agent's account is the maker judging itself); statement cut to what it adds
