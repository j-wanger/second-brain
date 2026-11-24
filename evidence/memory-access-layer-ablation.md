---
name: With both access layers off, most recalled rows were outside the asker's grant
kind: finding
attached_to:
  - {to: agent-reads-with-askers-access, as: evidence+}
---
In a scripted probe of a shared memory, with the per-member token and per-request source list both off, 2,954 of 4,080 returned rows were outside the member's grant, 2,310 of them other members' direct-message facts; either layer alone returned 0.

## Sources
- sources/repos/garrytan__g-harness-evals.md: docs/gbrain-arm.md; keyless, no model in the loop, one dev store at one commit; measures retrieval, not agent behaviour

## History
- 2026-11-23 b179: created from g-harness-evals note item 33 (measurement lens)
